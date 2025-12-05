from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, auth
from database import get_db
from config import settings
import httpx
import json

router = APIRouter(prefix="/api/chat", tags=["chat"])


async def get_lm_studio_response(messages: list, host_profile: models.HostProfile) -> str:
    """LM Studioからレスポンスを取得"""
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{settings.LM_STUDIO_API_BASE}/chat/completions",
                json={
                    "model": settings.LM_STUDIO_MODEL,
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 500,
                    "stream": False
                }
            )
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]
    except httpx.HTTPError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"LM Studioとの通信に失敗しました: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"AI応答の生成に失敗しました: {str(e)}"
        )


@router.get("/{matching_id}/messages", response_model=List[schemas.ChatMessageResponse])
def get_chat_messages(
    matching_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    # マッチング存在チェック
    matching = db.query(models.Matching).filter(
        models.Matching.id == matching_id
    ).first()
    
    if not matching:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="マッチングが見つかりません"
        )
    
    # アクセス権限チェック
    if current_user.role == models.UserRole.STUDENT:
        if matching.student_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="このチャットにアクセスする権限がありません"
            )
    else:
        host_profile = db.query(models.HostProfile).filter(
            models.HostProfile.user_id == current_user.id
        ).first()
        if not host_profile or matching.host_id != host_profile.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="このチャットにアクセスする権限がありません"
            )
    
    messages = db.query(models.ChatMessage).filter(
        models.ChatMessage.matching_id == matching_id
    ).order_by(models.ChatMessage.created_at).all()
    
    return messages


@router.post("/{matching_id}/send", response_model=schemas.ChatResponse)
async def send_message(
    matching_id: int,
    message_data: schemas.ChatMessageCreate,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    # マッチング取得
    matching = db.query(models.Matching).filter(
        models.Matching.id == matching_id
    ).first()
    
    if not matching:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="マッチングが見つかりません"
        )
    
    # アクセス権限チェック (学生のみ)
    if current_user.role != models.UserRole.STUDENT or matching.student_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="メッセージを送信する権限がありません"
        )
    
    # ユーザーメッセージを保存
    user_message = models.ChatMessage(
        matching_id=matching_id,
        user_id=current_user.id,
        is_ai=False,
        message=message_data.message
    )
    db.add(user_message)
    db.commit()
    
    # ホスト情報取得
    host_profile = db.query(models.HostProfile).filter(
        models.HostProfile.id == matching.host_id
    ).first()
    
    if not host_profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ホスト情報が見つかりません"
        )
    
    # 過去の会話履歴を取得
    previous_messages = db.query(models.ChatMessage).filter(
        models.ChatMessage.matching_id == matching_id
    ).order_by(models.ChatMessage.created_at).limit(10).all()
    
    # LM Studio用のメッセージを構築
    try:
        # 会話履歴を構築
        conversation_history = []
        for msg in previous_messages[:-1]:  # 最後のメッセージ(今送信したもの)は除く
            role = "assistant" if msg.is_ai else "user"
            conversation_history.append({
                "role": role,
                "content": msg.message
            })
        
        # システムプロンプトと会話履歴を含めてリクエスト
        messages = [
            {"role": "system", "content": host_profile.ai_prompt or "あなたはホストファミリーとして留学生と会話しています。"}
        ] + conversation_history + [
            {"role": "user", "content": message_data.message}
        ]
        
        ai_response_text = await get_lm_studio_response(messages, host_profile)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"AI応答の生成に失敗しました: {str(e)}"
        )
    
    # AI応答を保存
    ai_message = models.ChatMessage(
        matching_id=matching_id,
        user_id=None,
        is_ai=True,
        message=ai_response_text
    )
    db.add(ai_message)
    db.commit()
    db.refresh(ai_message)
    
    return {
        "ai_message": ai_response_text,
        "message_id": ai_message.id
    }

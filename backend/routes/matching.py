from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, auth
from database import get_db
from datetime import datetime

router = APIRouter(prefix="/api/matching", tags=["matching"])


@router.post("/create", response_model=schemas.MatchingResponse)
def create_matching(
    matching_data: schemas.MatchingCreate,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    # 学生ロールチェック
    if current_user.role != models.UserRole.STUDENT:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="学生ユーザーのみがマッチングを開始できます"
        )
    
    # MBTIチェック
    if not current_user.mbti_type:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="MBTI診断を完了してください"
        )
    
    # ホスト存在チェック
    host = db.query(models.HostProfile).filter(
        models.HostProfile.id == matching_data.host_id
    ).first()
    
    if not host:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ホストが見つかりません"
        )
    
    # 既存のマッチングチェック
    existing_matching = db.query(models.Matching).filter(
        models.Matching.student_id == current_user.id,
        models.Matching.host_id == matching_data.host_id,
        models.Matching.status.in_([models.MatchingStatus.PENDING, models.MatchingStatus.CHATTING])
    ).first()
    
    if existing_matching:
        return existing_matching
    
    # 新規マッチング作成
    new_matching = models.Matching(
        student_id=current_user.id,
        host_id=matching_data.host_id,
        status=models.MatchingStatus.CHATTING
    )
    
    db.add(new_matching)
    db.commit()
    db.refresh(new_matching)
    
    return new_matching


@router.get("/my-matchings", response_model=List[schemas.MatchingResponse])
def get_my_matchings(
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    if current_user.role == models.UserRole.STUDENT:
        matchings = db.query(models.Matching).filter(
            models.Matching.student_id == current_user.id
        ).all()
    else:
        # ホストの場合
        host_profile = db.query(models.HostProfile).filter(
            models.HostProfile.user_id == current_user.id
        ).first()
        
        if not host_profile:
            return []
        
        matchings = db.query(models.Matching).filter(
            models.Matching.host_id == host_profile.id
        ).all()
    
    return matchings


@router.get("/{matching_id}", response_model=schemas.MatchingResponse)
def get_matching(
    matching_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    matching = db.query(models.Matching).filter(
        models.Matching.id == matching_id
    ).first()
    
    if not matching:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="マッチングが見つかりません"
        )
    
    # アクセス権限チェック
    host_profile = None
    if current_user.role == models.UserRole.HOST:
        host_profile = db.query(models.HostProfile).filter(
            models.HostProfile.user_id == current_user.id
        ).first()
    
    if current_user.role == models.UserRole.STUDENT:
        if matching.student_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="このマッチングにアクセスする権限がありません"
            )
    elif host_profile and matching.host_id != host_profile.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="このマッチングにアクセスする権限がありません"
        )
    
    return matching


@router.post("/{matching_id}/complete", response_model=schemas.MatchingResponse)
def complete_matching(
    matching_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    matching = db.query(models.Matching).filter(
        models.Matching.id == matching_id
    ).first()
    
    if not matching:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="マッチングが見つかりません"
        )
    
    # 学生のみが完了できる
    if current_user.role != models.UserRole.STUDENT or matching.student_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="この操作を実行する権限がありません"
        )
    
    matching.status = models.MatchingStatus.MATCHED
    matching.matched_at = datetime.utcnow()
    
    db.commit()
    db.refresh(matching)
    
    return matching


@router.post("/{matching_id}/apply", response_model=schemas.MatchingResponse)
def apply_homestay(
    matching_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    matching = db.query(models.Matching).filter(
        models.Matching.id == matching_id
    ).first()
    
    if not matching:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="マッチングが見つかりません"
        )
    
    if matching.status != models.MatchingStatus.MATCHED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="マッチングが完了していません"
        )
    
    # 学生のみが申し込みできる
    if current_user.role != models.UserRole.STUDENT or matching.student_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="この操作を実行する権限がありません"
        )
    
    matching.status = models.MatchingStatus.APPLIED
    
    db.commit()
    db.refresh(matching)
    
    return matching

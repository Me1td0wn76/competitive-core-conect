from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/hosts", tags=["hosts"])


@router.post("/profile", response_model=schemas.HostProfile)
def create_host_profile(
    profile: schemas.HostProfileCreate,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    # ホストロールチェック
    if current_user.role != models.UserRole.HOST:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="ホストユーザーのみがプロフィールを作成できます"
        )
    
    # 既存のプロフィールチェック
    existing_profile = db.query(models.HostProfile).filter(
        models.HostProfile.user_id == current_user.id
    ).first()
    
    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="プロフィールは既に存在します"
        )
    
    # AIプロンプトを生成
    ai_prompt = generate_host_ai_prompt(profile, current_user)
    
    # プロフィール作成
    db_profile = models.HostProfile(
        user_id=current_user.id,
        location=profile.location,
        address=profile.address,
        personality_traits=profile.personality_traits,
        favorite_foods=profile.favorite_foods,
        hobbies=profile.hobbies,
        house_rules=profile.house_rules,
        max_guests=profile.max_guests,
        price_per_month=profile.price_per_month,
        description=profile.description,
        ai_prompt=ai_prompt
    )
    
    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    
    return db_profile


@router.get("/profile/me", response_model=schemas.HostProfile)
def get_my_host_profile(
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    profile = db.query(models.HostProfile).filter(
        models.HostProfile.user_id == current_user.id
    ).first()
    
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="プロフィールが見つかりません"
        )
    
    return profile


@router.put("/profile", response_model=schemas.HostProfile)
def update_host_profile(
    profile: schemas.HostProfileCreate,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    db_profile = db.query(models.HostProfile).filter(
        models.HostProfile.user_id == current_user.id
    ).first()
    
    if not db_profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="プロフィールが見つかりません"
        )
    
    # プロフィール更新
    db_profile.location = profile.location
    db_profile.address = profile.address
    db_profile.personality_traits = profile.personality_traits
    db_profile.favorite_foods = profile.favorite_foods
    db_profile.hobbies = profile.hobbies
    db_profile.house_rules = profile.house_rules
    db_profile.max_guests = profile.max_guests
    db_profile.price_per_month = profile.price_per_month
    db_profile.description = profile.description
    db_profile.ai_prompt = generate_host_ai_prompt(profile, current_user)
    
    db.commit()
    db.refresh(db_profile)
    
    return db_profile


@router.get("/search", response_model=List[schemas.HostWithUser])
def search_hosts(
    location: Optional[str] = None,
    max_price: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_active_user)
):
    query = db.query(models.HostProfile).join(models.User)
    
    if location:
        query = query.filter(models.HostProfile.location.contains(location))
    
    if max_price:
        query = query.filter(models.HostProfile.price_per_month <= max_price)
    
    hosts = query.all()
    
    result = []
    for host in hosts:
        result.append({
            "id": host.id,
            "user_id": host.user_id,
            "location": host.location,
            "description": host.description,
            "price_per_month": host.price_per_month,
            "max_guests": host.max_guests,
            "user": host.user
        })
    
    return result


@router.get("/{host_id}", response_model=schemas.HostProfile)
def get_host_profile(host_id: int, db: Session = Depends(get_db)):
    profile = db.query(models.HostProfile).filter(
        models.HostProfile.id == host_id
    ).first()
    
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ホストが見つかりません"
        )
    
    return profile


def generate_host_ai_prompt(profile: schemas.HostProfileCreate, user: models.User) -> str:
    """ホストの情報からAI用のプロンプトを生成"""
    prompt = f"""あなたは{user.full_name}というホストファミリーの一員として、留学生と会話をします。
    
以下はあなたの情報です:
- 場所: {profile.location}
- 性格: {profile.personality_traits or '情報なし'}
- 好きな食べ物: {profile.favorite_foods or '情報なし'}
- 趣味: {profile.hobbies or '情報なし'}
- ハウスルール: {profile.house_rules or '特になし'}
- 自己紹介: {profile.description or '情報なし'}

留学生と自然で親しみやすい会話を心がけてください。
あなたの性格や価値観を反映させながら、留学生の質問に答えてください。
家族として受け入れる準備ができているか、一緒に生活できそうかを見極めるために、
お互いを理解するための会話を進めてください。"""
    
    return prompt

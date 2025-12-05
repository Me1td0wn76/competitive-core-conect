from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from models import UserRole, MatchingStatus


# ユーザー関連
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRole


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class User(UserBase):
    id: int
    mbti_type: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


# MBTI診断関連
class MBTIAnswer(BaseModel):
    question_id: int
    score: int  # 1-5のスケール


class MBTISubmission(BaseModel):
    answers: List[MBTIAnswer]


class MBTIResult(BaseModel):
    mbti_type: str
    dimensions: dict


class MBTIQuestionResponse(BaseModel):
    id: int
    question_text: str
    order_num: int

    class Config:
        from_attributes = True


# ホストプロフィール関連
class HostProfileBase(BaseModel):
    location: str
    address: str
    personality_traits: Optional[str] = None
    favorite_foods: Optional[str] = None
    hobbies: Optional[str] = None
    house_rules: Optional[str] = None
    max_guests: int = 1
    price_per_month: Optional[int] = None
    description: Optional[str] = None


class HostProfileCreate(HostProfileBase):
    pass


class HostProfile(HostProfileBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class HostWithUser(BaseModel):
    id: int
    user_id: int
    location: str
    description: Optional[str]
    price_per_month: Optional[int]
    max_guests: int
    user: User

    class Config:
        from_attributes = True


# マッチング関連
class MatchingCreate(BaseModel):
    host_id: int


class MatchingResponse(BaseModel):
    id: int
    student_id: int
    host_id: int
    status: MatchingStatus
    created_at: datetime
    matched_at: Optional[datetime]

    class Config:
        from_attributes = True


# チャット関連
class ChatMessageCreate(BaseModel):
    message: str


class ChatMessageResponse(BaseModel):
    id: int
    matching_id: int
    user_id: Optional[int]
    is_ai: bool
    message: str
    created_at: datetime

    class Config:
        from_attributes = True


class ChatResponse(BaseModel):
    ai_message: str
    message_id: int

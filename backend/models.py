from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base
import enum


class UserRole(str, enum.Enum):
    STUDENT = "student"
    HOST = "host"


class MatchingStatus(str, enum.Enum):
    PENDING = "pending"
    CHATTING = "chatting"
    MATCHED = "matched"
    REJECTED = "rejected"
    APPLIED = "applied"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    mbti_type = Column(String(4), nullable=True)  # INTJ, ENFP, etc.
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    host_profile = relationship("HostProfile", back_populates="user", uselist=False)
    student_matches = relationship("Matching", foreign_keys="[Matching.student_id]", back_populates="student")
    chat_messages = relationship("ChatMessage", back_populates="user")


class HostProfile(Base):
    __tablename__ = "host_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    location = Column(String(255), nullable=False)
    address = Column(String(255), nullable=False)
    personality_traits = Column(Text, nullable=True)  # JSON string
    favorite_foods = Column(Text, nullable=True)  # JSON string
    hobbies = Column(Text, nullable=True)  # JSON string
    house_rules = Column(Text, nullable=True)
    available_from = Column(DateTime, nullable=True)
    max_guests = Column(Integer, default=1)
    price_per_month = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
    ai_prompt = Column(Text, nullable=True)  # カスタムAIプロンプト
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="host_profile")
    host_matches = relationship("Matching", foreign_keys="[Matching.host_id]", back_populates="host")


class MBTIQuestion(Base):
    __tablename__ = "mbti_questions"

    id = Column(Integer, primary_key=True, index=True)
    question_text = Column(Text, nullable=False)
    dimension = Column(String(1), nullable=False)  # E/I, S/N, T/F, J/P
    is_reverse = Column(Boolean, default=False)  # 逆転項目かどうか
    order_num = Column(Integer, nullable=False)


class Matching(Base):
    __tablename__ = "matchings"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    host_id = Column(Integer, ForeignKey("host_profiles.id"))
    status = Column(Enum(MatchingStatus), default=MatchingStatus.PENDING)
    created_at = Column(DateTime, default=datetime.utcnow)
    matched_at = Column(DateTime, nullable=True)
    
    # Relationships
    student = relationship("User", foreign_keys=[student_id], back_populates="student_matches")
    host = relationship("HostProfile", foreign_keys=[host_id], back_populates="host_matches")
    chat_messages = relationship("ChatMessage", back_populates="matching")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    matching_id = Column(Integer, ForeignKey("matchings.id"))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)  # Null if AI message
    is_ai = Column(Boolean, default=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    matching = relationship("Matching", back_populates="chat_messages")
    user = relationship("User", back_populates="chat_messages")

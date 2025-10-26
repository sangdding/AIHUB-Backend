from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# 뉴스레터 스키마 임포트
from app.schemas.newsletter import (
    NewsletterBase,
    NewsletterCreate,
    NewsletterUpdate,
    NewsletterInDB,
    NewsletterResponse
)

# AI 서비스 스키마 임포트
from app.schemas.service import (
    AIServiceBase,
    AIServiceCreate,
    AIServiceUpdate,
    AIServiceInDB,
    AIServiceResponse
)

# 커뮤니티 스키마 임포트
from app.schemas.community import (
    CommentBase,
    CommentCreate,
    CommentInDB,
    CommentResponse,
    AnswerBase,
    AnswerCreate,
    AnswerInDB,
    AnswerResponse,
    CommunityPostBase,
    CommunityPostCreate,
    CommunityPostUpdate,
    CommunityPostInDB,
    CommunityPostResponse
)
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class NewsletterBase(BaseModel):
    """뉴스레터 기본 스키마"""
    title: str = Field(..., description="뉴스레터 제목", max_length=200)
    summary: str = Field(..., description="뉴스레터 요약", max_length=500)
    content: str = Field(..., description="뉴스레터 내용")
    author: str = Field(..., description="작성자", max_length=100)
    thumbnail: Optional[str] = Field(None, description="썸네일 이미지 URL", max_length=255)
    date: datetime = Field(..., description="발행일")

class NewsletterCreate(NewsletterBase):
    """뉴스레터 생성 스키마"""
    pass

class NewsletterUpdate(BaseModel):
    """뉴스레터 업데이트 스키마"""
    title: Optional[str] = Field(None, description="뉴스레터 제목", max_length=200)
    summary: Optional[str] = Field(None, description="뉴스레터 요약", max_length=500)
    content: Optional[str] = Field(None, description="뉴스레터 내용")
    author: Optional[str] = Field(None, description="작성자", max_length=100)
    thumbnail: Optional[str] = Field(None, description="썸네일 이미지 URL", max_length=255)
    date: Optional[datetime] = Field(None, description="발행일")

class NewsletterInDB(NewsletterBase):
    """DB에 저장된 뉴스레터 스키마"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class NewsletterResponse(NewsletterInDB):
    """API 응답용 뉴스레터 스키마"""
    pass

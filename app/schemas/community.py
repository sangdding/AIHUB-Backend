from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field

class CommentBase(BaseModel):
    """댓글 기본 스키마"""
    content: str = Field(..., description="댓글 내용")
    author: str = Field(..., description="작성자", max_length=100)

class CommentCreate(CommentBase):
    """댓글 생성 스키마"""
    pass

class CommentInDB(CommentBase):
    """DB에 저장된 댓글 스키마"""
    id: int
    post_id: int
    date: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CommentResponse(CommentBase):
    """API 응답용 댓글 스키마"""
    id: int
    date: datetime

    class Config:
        from_attributes = True

class AnswerBase(BaseModel):
    """답변 기본 스키마"""
    content: str = Field(..., description="답변 내용")
    author: str = Field(..., description="작성자", max_length=100)

class AnswerCreate(AnswerBase):
    """답변 생성 스키마"""
    pass

class AnswerInDB(AnswerBase):
    """DB에 저장된 답변 스키마"""
    id: int
    post_id: int
    is_accepted: bool
    date: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AnswerResponse(AnswerBase):
    """API 응답용 답변 스키마"""
    id: int
    is_accepted: bool
    date: datetime

    class Config:
        from_attributes = True

class CommunityPostBase(BaseModel):
    """커뮤니티 게시글 기본 스키마"""
    title: str = Field(..., description="게시글 제목", max_length=200)
    content: str = Field(..., description="게시글 내용")
    author: str = Field(..., description="작성자", max_length=100)
    category: str = Field(..., description="게시글 카테고리", max_length=50)
    company: Optional[str] = Field(None, description="회사명", max_length=100)

class CommunityPostCreate(CommunityPostBase):
    """커뮤니티 게시글 생성 스키마"""
    pass

class CommunityPostUpdate(BaseModel):
    """커뮤니티 게시글 업데이트 스키마"""
    title: Optional[str] = Field(None, description="게시글 제목", max_length=200)
    content: Optional[str] = Field(None, description="게시글 내용")
    category: Optional[str] = Field(None, description="게시글 카테고리", max_length=50)
    company: Optional[str] = Field(None, description="회사명", max_length=100)

class CommunityPostInDB(CommunityPostBase):
    """DB에 저장된 커뮤니티 게시글 스키마"""
    id: int
    views: int
    likes: int
    date: datetime
    created_at: datetime
    updated_at: datetime
    comments: List[CommentInDB] = []
    answers: List[AnswerInDB] = []

    class Config:
        from_attributes = True

class CommunityPostResponse(CommunityPostBase):
    """API 응답용 커뮤니티 게시글 스키마"""
    id: int
    views: int
    likes: int
    date: datetime
    comments: Optional[List[CommentResponse]] = None
    answers: Optional[List[AnswerResponse]] = None

    class Config:
        from_attributes = True

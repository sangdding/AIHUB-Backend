from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.models import Base

class CommunityPost(Base):
    """
    커뮤니티 게시글 모델
    
    커뮤니티 게시글 정보를 저장하는 모델입니다.
    """
    __tablename__ = "community_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    author = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False, index=True)  # qna, faq, best-case
    company = Column(String(100), nullable=True)
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    
    # 관계 설정
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    answers = relationship("Answer", back_populates="post", cascade="all, delete-orphan")

class Comment(Base):
    """
    댓글 모델
    
    게시글에 달린 댓글 정보를 저장하는 모델입니다.
    """
    __tablename__ = "comments"
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    author = Column(String(100), nullable=False)
    post_id = Column(Integer, ForeignKey("community_posts.id"), nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    
    # 관계 설정
    post = relationship("CommunityPost", back_populates="comments")

class Answer(Base):
    """
    답변 모델
    
    Q&A 게시글에 달린 답변 정보를 저장하는 모델입니다.
    """
    __tablename__ = "answers"
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    author = Column(String(100), nullable=False)
    post_id = Column(Integer, ForeignKey("community_posts.id"), nullable=False)
    is_accepted = Column(Boolean, default=False)
    date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    
    # 관계 설정
    post = relationship("CommunityPost", back_populates="answers")

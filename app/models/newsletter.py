from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.models import Base

class Newsletter(Base):
    """
    뉴스레터 모델
    
    뉴스레터 컨텐츠를 저장하는 모델입니다.
    """
    __tablename__ = "newsletters"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    summary = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    author = Column(String(100), nullable=False)
    thumbnail = Column(String(255), nullable=True)
    date = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

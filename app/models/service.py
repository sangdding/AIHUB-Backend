from sqlalchemy import Column, Integer, String, Text, ARRAY
from sqlalchemy.dialects.postgresql import ARRAY
from app.models import Base

class AIService(Base):
    """
    AI 서비스 모델
    
    AI 서비스 정보를 저장하는 모델입니다.
    """
    __tablename__ = "ai_services"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    thumbnail = Column(String(255), nullable=True)
    path = Column(String(100), nullable=False, unique=True)
    features = Column(ARRAY(String), nullable=True)
    detail_content = Column(Text, nullable=True)
    use_cases = Column(Text, nullable=True)
    pricing_info = Column(Text, nullable=True)
    api_docs = Column(Text, nullable=True)

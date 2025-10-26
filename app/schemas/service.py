from typing import List, Optional
from pydantic import BaseModel, Field

class AIServiceBase(BaseModel):
    """AI 서비스 기본 스키마"""
    title: str = Field(..., description="서비스 제목", max_length=100)
    description: str = Field(..., description="서비스 설명")
    thumbnail: Optional[str] = Field(None, description="썸네일 이미지 URL", max_length=255)
    path: str = Field(..., description="서비스 경로", max_length=100)
    features: Optional[List[str]] = Field(None, description="서비스 기능 목록")
    detail_content: Optional[str] = Field(None, description="서비스 상세 내용")
    use_cases: Optional[str] = Field(None, description="사용 사례")
    pricing_info: Optional[str] = Field(None, description="가격 정보")
    api_docs: Optional[str] = Field(None, description="API 문서")

class AIServiceCreate(AIServiceBase):
    """AI 서비스 생성 스키마"""
    pass

class AIServiceUpdate(BaseModel):
    """AI 서비스 업데이트 스키마"""
    title: Optional[str] = Field(None, description="서비스 제목", max_length=100)
    description: Optional[str] = Field(None, description="서비스 설명")
    thumbnail: Optional[str] = Field(None, description="썸네일 이미지 URL", max_length=255)
    path: Optional[str] = Field(None, description="서비스 경로", max_length=100)
    features: Optional[List[str]] = Field(None, description="서비스 기능 목록")
    detail_content: Optional[str] = Field(None, description="서비스 상세 내용")
    use_cases: Optional[str] = Field(None, description="사용 사례")
    pricing_info: Optional[str] = Field(None, description="가격 정보")
    api_docs: Optional[str] = Field(None, description="API 문서")

class AIServiceInDB(AIServiceBase):
    """DB에 저장된 AI 서비스 스키마"""
    id: int

    class Config:
        from_attributes = True

class AIServiceResponse(AIServiceInDB):
    """API 응답용 AI 서비스 스키마"""
    pass

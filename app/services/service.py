import json
from typing import List, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.service import AIService
from app.schemas.service import AIServiceCreate, AIServiceUpdate

async def get_services(
    db: AsyncSession, 
    skip: int = 0, 
    limit: int = 100
) -> List[AIService]:
    """
    모든 AI 서비스 조회
    """
    result = await db.execute(
        select(AIService).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def get_service(db: AsyncSession, service_id: int) -> Optional[AIService]:
    """
    ID로 AI 서비스 조회
    """
    result = await db.execute(select(AIService).where(AIService.id == service_id))
    return result.scalars().first()

async def get_service_by_path(db: AsyncSession, path: str) -> Optional[AIService]:
    """
    경로로 AI 서비스 조회
    """
    result = await db.execute(select(AIService).where(AIService.path == path))
    return result.scalars().first()

async def create_service(db: AsyncSession, service: AIServiceCreate) -> AIService:
    """
    AI 서비스 생성
    """
    db_service = AIService(
        title=service.title,
        description=service.description,
        thumbnail=service.thumbnail,
        path=service.path,
        features=service.features,
        detail_content=service.detail_content,
        use_cases=service.use_cases,
        pricing_info=service.pricing_info,
        api_docs=service.api_docs
    )
    db.add(db_service)
    await db.commit()
    await db.refresh(db_service)
    return db_service

async def update_service(
    db: AsyncSession, 
    service_id: int, 
    service: AIServiceUpdate
) -> Optional[AIService]:
    """
    AI 서비스 업데이트
    """
    # 업데이트할 필드만 추출
    update_data = service.model_dump(exclude_unset=True)
    
    if not update_data:
        # 업데이트할 데이터가 없으면 기존 서비스 반환
        return await get_service(db, service_id)
    
    # PostgreSQL에서는 features를 그대로 사용
    
    # 업데이트 쿼리 실행
    await db.execute(
        update(AIService)
        .where(AIService.id == service_id)
        .values(**update_data)
    )
    await db.commit()
    
    # 업데이트된 서비스 반환
    return await get_service(db, service_id)

async def delete_service(db: AsyncSession, service_id: int) -> bool:
    """
    AI 서비스 삭제
    """
    # 삭제할 서비스 확인
    service = await get_service(db, service_id)
    if not service:
        return False
    
    # 삭제 쿼리 실행
    await db.execute(delete(AIService).where(AIService.id == service_id))
    await db.commit()
    return True

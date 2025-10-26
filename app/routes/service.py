import json
from typing import List, Optional
from litestar import Router, get, post, put, delete, Response
from litestar.exceptions import NotFoundException
from litestar.status_codes import HTTP_201_CREATED, HTTP_204_NO_CONTENT
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.service import AIService
from app.schemas.service import (
    AIServiceCreate, 
    AIServiceUpdate, 
    AIServiceResponse
)
from app.services.service import (
    get_services,
    get_service,
    get_service_by_path,
    create_service,
    update_service,
    delete_service
)

@get("/")
async def read_services(
    db: AsyncSession = get_db,
    skip: int = 0,
    limit: int = 100
) -> List[AIServiceResponse]:
    """
    모든 AI 서비스 조회
    """
    services = await get_services(db, skip=skip, limit=limit)
    return [AIServiceResponse.model_validate(service) for service in services]

@get("/{service_id:int}")
async def read_service_by_id(
    service_id: int,
    db: AsyncSession = get_db
) -> AIServiceResponse:
    """
    ID로 AI 서비스 조회
    """
    service = await get_service(db, service_id)
    if service is None:
        raise NotFoundException(f"Service with ID {service_id} not found")
    return AIServiceResponse.model_validate(service)

@get("/path/{path:str}")
async def read_service_by_path(
    path: str,
    db: AsyncSession = get_db
) -> AIServiceResponse:
    """
    경로로 AI 서비스 조회
    """
    service = await get_service_by_path(db, f"/services/{path}")
    if service is None:
        raise NotFoundException(f"Service with path /services/{path} not found")
    return AIServiceResponse.model_validate(service)

@post("/", status_code=HTTP_201_CREATED)
async def create_service_api(
    service: AIServiceCreate,
    db: AsyncSession = get_db
) -> AIServiceResponse:
    """
    AI 서비스 생성
    """
    db_service = await create_service(db, service)
    return AIServiceResponse.model_validate(db_service)

@put("/{service_id:int}")
async def update_service_api(
    service_id: int,
    service: AIServiceUpdate,
    db: AsyncSession = get_db
) -> AIServiceResponse:
    """
    AI 서비스 업데이트
    """
    db_service = await update_service(db, service_id, service)
    if db_service is None:
        raise NotFoundException(f"Service with ID {service_id} not found")
    return AIServiceResponse.model_validate(db_service)

@delete("/{service_id:int}", status_code=HTTP_204_NO_CONTENT)
async def delete_service_api(
    service_id: int,
    db: AsyncSession = get_db
) -> None:
    """
    AI 서비스 삭제
    """
    success = await delete_service(db, service_id)
    if not success:
        raise NotFoundException(f"Service with ID {service_id} not found")

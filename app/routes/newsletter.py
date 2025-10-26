from typing import List, Optional
from litestar import Router, get, post, put, delete, Response
from litestar.exceptions import NotFoundException
from litestar.status_codes import HTTP_201_CREATED, HTTP_204_NO_CONTENT
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.newsletter import Newsletter
from app.schemas.newsletter import (
    NewsletterCreate, 
    NewsletterUpdate, 
    NewsletterResponse
)
from app.services.newsletter import (
    get_newsletters,
    get_newsletter,
    create_newsletter,
    update_newsletter,
    delete_newsletter
)

@get("/")
async def read_newsletters(
    db: AsyncSession = get_db,
    skip: int = 0,
    limit: int = 100
) -> List[NewsletterResponse]:
    """
    모든 뉴스레터 조회
    """
    newsletters = await get_newsletters(db, skip=skip, limit=limit)
    return [NewsletterResponse.model_validate(newsletter) for newsletter in newsletters]

@get("/{newsletter_id:int}")
async def read_newsletter(
    newsletter_id: int,
    db: AsyncSession = get_db
) -> NewsletterResponse:
    """
    ID로 뉴스레터 조회
    """
    newsletter = await get_newsletter(db, newsletter_id)
    if newsletter is None:
        raise NotFoundException(f"Newsletter with ID {newsletter_id} not found")
    return NewsletterResponse.model_validate(newsletter)

@post("/", status_code=HTTP_201_CREATED)
async def create_newsletter_api(
    newsletter: NewsletterCreate,
    db: AsyncSession = get_db
) -> NewsletterResponse:
    """
    뉴스레터 생성
    """
    db_newsletter = await create_newsletter(db, newsletter)
    return NewsletterResponse.model_validate(db_newsletter)

@put("/{newsletter_id:int}")
async def update_newsletter_api(
    newsletter_id: int,
    newsletter: NewsletterUpdate,
    db: AsyncSession = get_db
) -> NewsletterResponse:
    """
    뉴스레터 업데이트
    """
    db_newsletter = await update_newsletter(db, newsletter_id, newsletter)
    if db_newsletter is None:
        raise NotFoundException(f"Newsletter with ID {newsletter_id} not found")
    return NewsletterResponse.model_validate(db_newsletter)

@delete("/{newsletter_id:int}", status_code=HTTP_204_NO_CONTENT)
async def delete_newsletter_api(
    newsletter_id: int,
    db: AsyncSession = get_db
) -> None:
    """
    뉴스레터 삭제
    """
    success = await delete_newsletter(db, newsletter_id)
    if not success:
        raise NotFoundException(f"Newsletter with ID {newsletter_id} not found")

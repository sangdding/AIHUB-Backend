from datetime import datetime
from typing import List, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.newsletter import Newsletter
from app.schemas.newsletter import NewsletterCreate, NewsletterUpdate

async def get_newsletters(
    db: AsyncSession, 
    skip: int = 0, 
    limit: int = 100
) -> List[Newsletter]:
    """
    모든 뉴스레터 조회
    """
    result = await db.execute(
        select(Newsletter).offset(skip).limit(limit).order_by(Newsletter.date.desc())
    )
    return result.scalars().all()

async def get_newsletter(db: AsyncSession, newsletter_id: int) -> Optional[Newsletter]:
    """
    ID로 뉴스레터 조회
    """
    result = await db.execute(select(Newsletter).where(Newsletter.id == newsletter_id))
    return result.scalars().first()

async def create_newsletter(db: AsyncSession, newsletter: NewsletterCreate) -> Newsletter:
    """
    뉴스레터 생성
    """
    db_newsletter = Newsletter(
        title=newsletter.title,
        summary=newsletter.summary,
        content=newsletter.content,
        author=newsletter.author,
        thumbnail=newsletter.thumbnail,
        date=newsletter.date
    )
    db.add(db_newsletter)
    await db.commit()
    await db.refresh(db_newsletter)
    return db_newsletter

async def update_newsletter(
    db: AsyncSession, 
    newsletter_id: int, 
    newsletter: NewsletterUpdate
) -> Optional[Newsletter]:
    """
    뉴스레터 업데이트
    """
    # 업데이트할 필드만 추출
    update_data = newsletter.model_dump(exclude_unset=True)
    
    if not update_data:
        # 업데이트할 데이터가 없으면 기존 뉴스레터 반환
        return await get_newsletter(db, newsletter_id)
    
    # 업데이트 쿼리 실행
    await db.execute(
        update(Newsletter)
        .where(Newsletter.id == newsletter_id)
        .values(**update_data)
    )
    await db.commit()
    
    # 업데이트된 뉴스레터 반환
    return await get_newsletter(db, newsletter_id)

async def delete_newsletter(db: AsyncSession, newsletter_id: int) -> bool:
    """
    뉴스레터 삭제
    """
    # 삭제할 뉴스레터 확인
    newsletter = await get_newsletter(db, newsletter_id)
    if not newsletter:
        return False
    
    # 삭제 쿼리 실행
    await db.execute(delete(Newsletter).where(Newsletter.id == newsletter_id))
    await db.commit()
    return True

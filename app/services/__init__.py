from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import User
from typing import Optional, List

class UserService:
    @staticmethod
    async def get_user_by_id(db: AsyncSession, user_id: int) -> Optional[User]:
        result = await db.execute(select(User).filter(User.id == user_id))
        return result.scalars().first()
    
    @staticmethod
    async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
        result = await db.execute(select(User).filter(User.email == email))
        return result.scalars().first()
    
    @staticmethod
    async def get_users(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[User]:
        result = await db.execute(select(User).offset(skip).limit(limit))
        return result.scalars().all()

# 뉴스레터 서비스 임포트
from app.services.newsletter import (
    get_newsletters,
    get_newsletter,
    create_newsletter,
    update_newsletter,
    delete_newsletter
)

# AI 서비스 서비스 임포트
from app.services.service import (
    get_services,
    get_service,
    get_service_by_path,
    create_service,
    update_service,
    delete_service
)

# 커뮤니티 서비스 임포트
from app.services.community import (
    get_posts_by_category,
    get_post,
    create_post,
    update_post,
    delete_post,
    like_post,
    create_comment,
    delete_comment,
    create_answer,
    accept_answer,
    delete_answer
)
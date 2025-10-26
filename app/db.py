import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.models import Base

# PostgreSQL 데이터베이스 URL
DATABASE_URL = os.environ.get(
    "DATABASE_URL", 
    "postgresql+asyncpg://postgres:25020013@localhost:5432/postgres"
)

# 비동기 엔진 생성
engine = create_async_engine(DATABASE_URL, echo=True)

# 비동기 세션 생성
async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

async def get_db() -> AsyncSession:
    """
    의존성 주입을 위한 데이터베이스 세션 생성
    """
    async with async_session() as session:
        yield session

async def init_db():
    """
    데이터베이스 초기화
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

from typing import List, Optional, Dict, Any
from sqlalchemy import select, update, delete, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload
from app.models.community import CommunityPost, Comment, Answer
from app.schemas.community import (
    CommunityPostCreate,
    CommunityPostUpdate,
    CommentCreate,
    AnswerCreate
)

# 게시글 관련 함수
async def get_posts_by_category(
    db: AsyncSession, 
    category: str,
    skip: int = 0, 
    limit: int = 100
) -> List[CommunityPost]:
    """
    카테고리별 게시글 조회
    """
    result = await db.execute(
        select(CommunityPost)
        .where(CommunityPost.category == category)
        .options(joinedload(CommunityPost.comments), joinedload(CommunityPost.answers))
        .order_by(CommunityPost.date.desc())
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()

async def get_post(
    db: AsyncSession, 
    post_id: int,
    with_view_increment: bool = False
) -> Optional[CommunityPost]:
    """
    ID로 게시글 조회
    """
    result = await db.execute(
        select(CommunityPost)
        .where(CommunityPost.id == post_id)
        .options(joinedload(CommunityPost.comments), joinedload(CommunityPost.answers))
    )
    post = result.scalars().first()
    
    # 조회수 증가
    if post and with_view_increment:
        post.views += 1
        await db.commit()
        await db.refresh(post)
    
    return post

async def create_post(
    db: AsyncSession, 
    post: CommunityPostCreate
) -> CommunityPost:
    """
    게시글 생성
    """
    db_post = CommunityPost(
        title=post.title,
        content=post.content,
        author=post.author,
        category=post.category,
        company=post.company,
        views=0,
        likes=0
    )
    db.add(db_post)
    await db.commit()
    await db.refresh(db_post)
    return db_post

async def update_post(
    db: AsyncSession, 
    post_id: int, 
    post: CommunityPostUpdate
) -> Optional[CommunityPost]:
    """
    게시글 업데이트
    """
    # 업데이트할 필드만 추출
    update_data = post.model_dump(exclude_unset=True)
    
    if not update_data:
        # 업데이트할 데이터가 없으면 기존 게시글 반환
        return await get_post(db, post_id)
    
    # 업데이트 쿼리 실행
    await db.execute(
        update(CommunityPost)
        .where(CommunityPost.id == post_id)
        .values(**update_data)
    )
    await db.commit()
    
    # 업데이트된 게시글 반환
    return await get_post(db, post_id)

async def delete_post(
    db: AsyncSession, 
    post_id: int
) -> bool:
    """
    게시글 삭제
    """
    # 삭제할 게시글 확인
    post = await get_post(db, post_id)
    if not post:
        return False
    
    # 삭제 쿼리 실행
    await db.execute(delete(CommunityPost).where(CommunityPost.id == post_id))
    await db.commit()
    return True

async def like_post(
    db: AsyncSession, 
    post_id: int
) -> Dict[str, Any]:
    """
    게시글 좋아요
    """
    post = await get_post(db, post_id)
    if not post:
        return {"success": False, "likes": 0}
    
    post.likes += 1
    await db.commit()
    await db.refresh(post)
    return {"success": True, "likes": post.likes}

# 댓글 관련 함수
async def create_comment(
    db: AsyncSession, 
    post_id: int, 
    comment: CommentCreate
) -> Optional[Comment]:
    """
    댓글 생성
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if not post:
        return None
    
    db_comment = Comment(
        content=comment.content,
        author=comment.author,
        post_id=post_id
    )
    db.add(db_comment)
    await db.commit()
    await db.refresh(db_comment)
    return db_comment

async def delete_comment(
    db: AsyncSession, 
    comment_id: int
) -> bool:
    """
    댓글 삭제
    """
    result = await db.execute(select(Comment).where(Comment.id == comment_id))
    comment = result.scalars().first()
    if not comment:
        return False
    
    await db.execute(delete(Comment).where(Comment.id == comment_id))
    await db.commit()
    return True

# 답변 관련 함수
async def create_answer(
    db: AsyncSession, 
    post_id: int, 
    answer: AnswerCreate
) -> Optional[Answer]:
    """
    답변 생성
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if not post or post.category != 'qna':
        return None
    
    db_answer = Answer(
        content=answer.content,
        author=answer.author,
        post_id=post_id,
        is_accepted=False
    )
    db.add(db_answer)
    await db.commit()
    await db.refresh(db_answer)
    return db_answer

async def accept_answer(
    db: AsyncSession, 
    post_id: int, 
    answer_id: int
) -> bool:
    """
    답변 채택
    """
    # 게시글과 답변 존재 확인
    post = await get_post(db, post_id)
    if not post or post.category != 'qna':
        return False
    
    result = await db.execute(
        select(Answer).where(Answer.id == answer_id, Answer.post_id == post_id)
    )
    answer = result.scalars().first()
    if not answer:
        return False
    
    # 기존 채택된 답변이 있으면 채택 해제
    await db.execute(
        update(Answer)
        .where(Answer.post_id == post_id, Answer.is_accepted == True)
        .values(is_accepted=False)
    )
    
    # 새로운 답변 채택
    answer.is_accepted = True
    await db.commit()
    return True

async def delete_answer(
    db: AsyncSession, 
    answer_id: int
) -> bool:
    """
    답변 삭제
    """
    result = await db.execute(select(Answer).where(Answer.id == answer_id))
    answer = result.scalars().first()
    if not answer:
        return False
    
    await db.execute(delete(Answer).where(Answer.id == answer_id))
    await db.commit()
    return True

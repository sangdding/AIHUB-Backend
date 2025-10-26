from typing import List, Dict, Any
from litestar import Router, get, post, put, delete, Response
from litestar.exceptions import NotFoundException
from litestar.status_codes import HTTP_201_CREATED, HTTP_204_NO_CONTENT
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.community import CommunityPost, Comment, Answer
from app.schemas.community import (
    CommunityPostCreate,
    CommunityPostUpdate,
    CommunityPostResponse,
    CommentCreate,
    CommentResponse,
    AnswerCreate,
    AnswerResponse
)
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

# 게시글 API
@get("/{category:str}")
async def read_posts(
    category: str,
    db: AsyncSession = get_db,
    skip: int = 0,
    limit: int = 100
) -> List[CommunityPostResponse]:
    """
    카테고리별 게시글 조회
    """
    posts = await get_posts_by_category(db, category, skip=skip, limit=limit)
    return [CommunityPostResponse.model_validate(post) for post in posts]

@get("/{category:str}/{post_id:int}")
async def read_post(
    category: str,
    post_id: int,
    db: AsyncSession = get_db
) -> CommunityPostResponse:
    """
    ID로 게시글 조회
    """
    post = await get_post(db, post_id, with_view_increment=True)
    if post is None or post.category != category:
        raise NotFoundException(f"Post with ID {post_id} not found in category {category}")
    return CommunityPostResponse.model_validate(post)

@post("/{category:str}", status_code=HTTP_201_CREATED)
async def create_post_api(
    category: str,
    post_data: CommunityPostCreate,
    db: AsyncSession = get_db
) -> CommunityPostResponse:
    """
    게시글 생성
    """
    # 카테고리 설정
    post_data.category = category
    
    db_post = await create_post(db, post_data)
    return CommunityPostResponse.model_validate(db_post)

@put("/{category:str}/{post_id:int}")
async def update_post_api(
    category: str,
    post_id: int,
    post_data: CommunityPostUpdate,
    db: AsyncSession = get_db
) -> CommunityPostResponse:
    """
    게시글 업데이트
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if post is None or post.category != category:
        raise NotFoundException(f"Post with ID {post_id} not found in category {category}")
    
    updated_post = await update_post(db, post_id, post_data)
    return CommunityPostResponse.model_validate(updated_post)

@delete("/{category:str}/{post_id:int}", status_code=HTTP_204_NO_CONTENT)
async def delete_post_api(
    category: str,
    post_id: int,
    db: AsyncSession = get_db
) -> None:
    """
    게시글 삭제
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if post is None or post.category != category:
        raise NotFoundException(f"Post with ID {post_id} not found in category {category}")
    
    success = await delete_post(db, post_id)
    if not success:
        raise NotFoundException(f"Post with ID {post_id} not found")

@put("/{category:str}/{post_id:int}/like")
async def like_post_api(
    category: str,
    post_id: int,
    db: AsyncSession = get_db
) -> Dict[str, Any]:
    """
    게시글 좋아요
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if post is None or post.category != category:
        raise NotFoundException(f"Post with ID {post_id} not found in category {category}")
    
    result = await like_post(db, post_id)
    return result

# 댓글 API
@post("/{category:str}/{post_id:int}/comments", status_code=HTTP_201_CREATED)
async def create_comment_api(
    category: str,
    post_id: int,
    comment_data: CommentCreate,
    db: AsyncSession = get_db
) -> CommentResponse:
    """
    댓글 생성
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if post is None or post.category != category:
        raise NotFoundException(f"Post with ID {post_id} not found in category {category}")
    
    db_comment = await create_comment(db, post_id, comment_data)
    if db_comment is None:
        raise NotFoundException(f"Post with ID {post_id} not found")
    
    return CommentResponse.model_validate(db_comment)

@delete("/{category:str}/{post_id:int}/comments/{comment_id:int}", status_code=HTTP_204_NO_CONTENT)
async def delete_comment_api(
    category: str,
    post_id: int,
    comment_id: int,
    db: AsyncSession = get_db
) -> None:
    """
    댓글 삭제
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if post is None or post.category != category:
        raise NotFoundException(f"Post with ID {post_id} not found in category {category}")
    
    success = await delete_comment(db, comment_id)
    if not success:
        raise NotFoundException(f"Comment with ID {comment_id} not found")

# 답변 API (Q&A 전용)
@post("/qna/{post_id:int}/answers", status_code=HTTP_201_CREATED)
async def create_answer_api(
    post_id: int,
    answer_data: AnswerCreate,
    db: AsyncSession = get_db
) -> AnswerResponse:
    """
    답변 생성 (Q&A 전용)
    """
    db_answer = await create_answer(db, post_id, answer_data)
    if db_answer is None:
        raise NotFoundException(f"Post with ID {post_id} not found or not a Q&A post")
    
    return AnswerResponse.model_validate(db_answer)

@put("/qna/{post_id:int}/answers/{answer_id:int}/accept")
async def accept_answer_api(
    post_id: int,
    answer_id: int,
    db: AsyncSession = get_db
) -> Dict[str, bool]:
    """
    답변 채택 (Q&A 전용)
    """
    success = await accept_answer(db, post_id, answer_id)
    if not success:
        raise NotFoundException(f"Post with ID {post_id} or Answer with ID {answer_id} not found")
    
    return {"success": True}

@delete("/qna/{post_id:int}/answers/{answer_id:int}", status_code=HTTP_204_NO_CONTENT)
async def delete_answer_api(
    post_id: int,
    answer_id: int,
    db: AsyncSession = get_db
) -> None:
    """
    답변 삭제 (Q&A 전용)
    """
    # 게시글 존재 확인
    post = await get_post(db, post_id)
    if post is None or post.category != 'qna':
        raise NotFoundException(f"Q&A Post with ID {post_id} not found")
    
    success = await delete_answer(db, answer_id)
    if not success:
        raise NotFoundException(f"Answer with ID {answer_id} not found")

from litestar import Router
from litestar.handlers import get
from app.routes.newsletter import (
    read_newsletters,
    read_newsletter,
    create_newsletter_api,
    update_newsletter_api,
    delete_newsletter_api
)
from app.routes.service import (
    read_services,
    read_service_by_id,
    read_service_by_path,
    create_service_api,
    update_service_api,
    delete_service_api
)
from app.routes.community import (
    read_posts,
    read_post,
    create_post_api,
    update_post_api,
    delete_post_api,
    like_post_api,
    create_comment_api,
    delete_comment_api,
    create_answer_api,
    accept_answer_api,
    delete_answer_api
)

@get("/")
async def root() -> dict:
    return {"message": "AIHub API 서버에 오신 것을 환영합니다!"}

# 뉴스레터 라우터 설정
newsletter_router = Router(
    path="/newsletters",
    route_handlers=[
        read_newsletters,
        read_newsletter,
        create_newsletter_api,
        update_newsletter_api,
        delete_newsletter_api
    ],
    tags=["newsletters"]
)

# AI 서비스 라우터 설정
service_router = Router(
    path="/services",
    route_handlers=[
        read_services,
        read_service_by_id,
        read_service_by_path,
        create_service_api,
        update_service_api,
        delete_service_api
    ],
    tags=["services"]
)

# 커뮤니티 라우터 설정
community_router = Router(
    path="/community",
    route_handlers=[
        read_posts,
        read_post,
        create_post_api,
        update_post_api,
        delete_post_api,
        like_post_api,
        create_comment_api,
        delete_comment_api,
        create_answer_api,
        accept_answer_api,
        delete_answer_api
    ],
    tags=["community"]
)

# API 라우터 설정
api_router = Router(
    path="/api", 
    route_handlers=[root, newsletter_router, service_router, community_router]
)

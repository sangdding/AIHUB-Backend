from litestar import Litestar
from litestar.config.cors import CORSConfig
from app.routes import api_router
from app.db import init_db

# CORS 설정
cors_config = CORSConfig(
    allow_origins=["*"],
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    allow_credentials=True,
)

# 애플리케이션 생성
app = Litestar(
    route_handlers=[api_router],
    cors_config=cors_config,
    debug=True,
)

# 애플리케이션 시작 시 DB 초기화
@app.lifespan
async def lifespan(app: Litestar):
    await init_db()
    yield

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

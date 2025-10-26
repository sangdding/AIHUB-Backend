# AIHub 백엔드

AIHub 애플리케이션의 백엔드 서버입니다. PostgreSQL 데이터베이스와 Litestar 프레임워크를 사용하여 구현되었습니다.

## 기술 스택

- Python 3.9+
- Litestar (FastAPI 기반 웹 프레임워크)
- SQLAlchemy (ORM)
- PostgreSQL (데이터베이스)
- Pydantic (데이터 검증)
- Alembic (데이터베이스 마이그레이션)

## 설치 및 실행

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. PostgreSQL 설정

PostgreSQL 데이터베이스를 설치하고 다음과 같이 설정합니다:

```bash
# PostgreSQL 서버 실행 (시스템에 따라 다를 수 있음)
# Windows: PostgreSQL 서비스가 자동으로 실행됩니다.
# Linux: sudo service postgresql start
# macOS: brew services start postgresql

# 데이터베이스 생성
createdb aihub
```

또는 환경 변수를 통해 데이터베이스 연결 정보를 설정할 수 있습니다:

```bash
export DATABASE_URL="postgresql+asyncpg://username:password@localhost:5432/aihub"
```

### 3. 초기 데이터 마이그레이션

```bash
# 데이터베이스 테이블 생성 및 초기 데이터 마이그레이션
python -m app.scripts.seed_newsletters
```

### 4. 서버 실행

```bash
python main.py
```

서버는 기본적으로 http://localhost:8000 에서 실행됩니다.

## API 엔드포인트

### 뉴스레터 API

- `GET /api/newsletters/` - 모든 뉴스레터 조회
- `GET /api/newsletters/{id}` - ID로 뉴스레터 조회
- `POST /api/newsletters/` - 뉴스레터 생성
- `PUT /api/newsletters/{id}` - 뉴스레터 업데이트
- `DELETE /api/newsletters/{id}` - 뉴스레터 삭제

## 개발 참고사항

- 개발 모드에서는 `uvicorn`을 사용하여 자동 리로드 기능을 활용할 수 있습니다:
  ```bash
  uvicorn main:app --reload
  ```

- API 문서는 서버 실행 후 다음 URL에서 확인할 수 있습니다:
  - Swagger UI: http://localhost:8000/schema/swagger
  - ReDoc: http://localhost:8000/schema/redoc
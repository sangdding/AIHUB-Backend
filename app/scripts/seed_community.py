"""
커뮤니티 초기 데이터 마이그레이션 스크립트

이 스크립트는 목업 데이터를 PostgreSQL 데이터베이스에 마이그레이션합니다.
"""

import asyncio
import sys
import os
from datetime import datetime
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

# 상위 디렉토리를 모듈 검색 경로에 추가
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.models.community import CommunityPost, Comment, Answer
from app.db import DATABASE_URL

# 목업 커뮤니티 데이터
COMMUNITY_DATA = {
    "qna": [
        {
            "title": "AI 번역기에서 전문 용어 번역은 어떻게 하나요?",
            "content": "의학 분야 논문을 번역하려고 하는데, 전문 용어가 정확하게 번역되지 않습니다. 어떤 설정을 사용해야 할까요?",
            "author": "의학박사",
            "date": datetime(2025, 10, 20),
            "answers": [
                {
                    "content": "전문 분야 설정에서 \"의학\" 카테고리를 선택하시고, 용어집 기능을 활용하시면 좋습니다. 자주 사용하는 전문 용어는 직접 용어집에 추가할 수도 있습니다.",
                    "author": "AI전문가",
                    "date": datetime(2025, 10, 21),
                    "is_accepted": True
                }
            ]
        },
        {
            "title": "AI 이미지 생성기에서 특정 스타일 유지하는 방법",
            "content": "동일한 캐릭터를 여러 포즈로 생성하고 싶은데, 매번 다른 스타일로 나옵니다. 일관성을 유지하는 방법이 있을까요?",
            "author": "디자이너",
            "date": datetime(2025, 10, 18),
            "answers": [
                {
                    "content": "스타일 고정 기능을 사용해보세요. 첫 이미지 생성 후 \"이 스타일 저장\" 버튼을 클릭하면 다음 생성에도 동일한 스타일을 적용할 수 있습니다.",
                    "author": "그래픽마스터",
                    "date": datetime(2025, 10, 19),
                    "is_accepted": False
                }
            ]
        }
    ],
    "faq": [
        {
            "title": "비밀번호를 잊어버렸을 때 어떻게 해야 하나요?",
            "content": "로그인 페이지에서 \"비밀번호 찾기\" 버튼을 클릭하시면 가입시 등록한 이메일로 비밀번호 재설정 링크를 받으실 수 있습니다.",
            "author": "AIHub 관리자",
            "date": datetime(2025, 10, 1),
            "category": "계정 관리"
        },
        {
            "title": "AI 서비스 사용량은 어떻게 확인할 수 있나요?",
            "content": "마이페이지 > 사용 현황 메뉴에서 각 서비스별 사용량과 남은 크레딧을 확인하실 수 있습니다.",
            "author": "AIHub 관리자",
            "date": datetime(2025, 10, 1),
            "category": "서비스 이용"
        },
        {
            "title": "서비스 구독은 언제든지 취소할 수 있나요?",
            "content": "네, 언제든지 마이페이지 > 구독 관리에서 구독을 취소하실 수 있습니다. 취소 후에도 현재 결제 주기가 끝날 때까지는 서비스를 이용하실 수 있습니다.",
            "author": "AIHub 관리자",
            "date": datetime(2025, 10, 1),
            "category": "결제"
        }
    ],
    "best-case": [
        {
            "title": "AI 번역기로 글로벌 마케팅 효율 200% 향상 사례",
            "content": "저희 회사는 20개국에 제품을 수출하고 있어 마케팅 자료 번역에 많은 시간과 비용이 들었습니다. AI 번역기를 도입한 후 번역 시간이 80% 단축되었고, 현지화 품질도 향상되어 전환율이 2배 증가했습니다. 특히 아시아 시장에서 큰 성과를 거두었으며, 번역 비용도 60% 절감할 수 있었습니다. AI 번역기의 전문 분야별 특화 번역 기능이 특히 유용했습니다.",
            "author": "마케팅팀장",
            "company": "글로벌테크",
            "date": datetime(2025, 10, 15),
            "comments": [
                {
                    "content": "저희도 비슷한 경험이 있습니다. 특히 아시아 시장 진출에 큰 도움이 되었어요.",
                    "author": "해외영업담당",
                    "date": datetime(2025, 10, 16)
                }
            ]
        },
        {
            "title": "AI 코드 어시스턴트로 개발 생산성 150% 향상",
            "content": "신규 프로젝트 개발 시 AI 코드 어시스턴트를 활용해 반복적인 코드 작성 시간을 줄이고, 버그 감지율을 높였습니다. 그 결과 개발 기간이 30% 단축되었고, 코드 품질도 향상되었습니다. 특히 Python과 TypeScript 개발에서 큰 효과를 보았으며, 테스트 코드 생성 기능이 매우 유용했습니다. 신규 입사자들의 온보딩 시간도 크게 줄어들어 팀 전체의 생산성이 향상되었습니다.",
            "author": "개발팀장",
            "company": "소프트솔루션",
            "date": datetime(2025, 10, 10),
            "comments": [
                {
                    "content": "어떤 프로그래밍 언어에서 가장 효과적이었나요?",
                    "author": "주니어개발자",
                    "date": datetime(2025, 10, 11)
                },
                {
                    "content": "Python과 TypeScript에서 특히 좋은 성능을 보였습니다. 특히 테스트 코드 생성에서 큰 도움이 되었어요.",
                    "author": "개발팀장",
                    "date": datetime(2025, 10, 12)
                }
            ]
        }
    ]
}

async def seed_community():
    """커뮤니티 데이터 시드 함수"""
    # 비동기 엔진 생성
    engine = create_async_engine(DATABASE_URL, echo=True)
    
    # 비동기 세션 생성
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    
    async with async_session() as session:
        # 기존 데이터 확인
        from sqlalchemy import select, func
        result = await session.execute(select(func.count()).select_from(CommunityPost))
        count = result.scalar()
        
        if count > 0:
            print(f"이미 {count}개의 커뮤니티 게시글 데이터가 존재합니다. 시드 작업을 건너뜁니다.")
            return
        
        # QnA 데이터 추가
        for post_data in COMMUNITY_DATA["qna"]:
            post = CommunityPost(
                title=post_data["title"],
                content=post_data["content"],
                author=post_data["author"],
                category="qna",
                date=post_data["date"],
                views=0,
                likes=0
            )
            session.add(post)
            await session.flush()  # ID 생성을 위해 flush
            
            # 답변 추가
            for answer_data in post_data["answers"]:
                answer = Answer(
                    content=answer_data["content"],
                    author=answer_data["author"],
                    post_id=post.id,
                    date=answer_data["date"],
                    is_accepted=answer_data["is_accepted"]
                )
                session.add(answer)
        
        # FAQ 데이터 추가
        for post_data in COMMUNITY_DATA["faq"]:
            post = CommunityPost(
                title=post_data["title"],
                content=post_data["content"],
                author=post_data["author"],
                category="faq",
                date=post_data["date"],
                views=0,
                likes=0
            )
            session.add(post)
        
        # Best Case 데이터 추가
        for post_data in COMMUNITY_DATA["best-case"]:
            post = CommunityPost(
                title=post_data["title"],
                content=post_data["content"],
                author=post_data["author"],
                company=post_data["company"],
                category="best-case",
                date=post_data["date"],
                views=0,
                likes=0
            )
            session.add(post)
            await session.flush()  # ID 생성을 위해 flush
            
            # 댓글 추가
            if "comments" in post_data:
                for comment_data in post_data["comments"]:
                    comment = Comment(
                        content=comment_data["content"],
                        author=comment_data["author"],
                        post_id=post.id,
                        date=comment_data["date"]
                    )
                    session.add(comment)
        
        # 변경사항 커밋
        await session.commit()
        print("커뮤니티 데이터가 성공적으로 추가되었습니다.")

if __name__ == "__main__":
    asyncio.run(seed_community())

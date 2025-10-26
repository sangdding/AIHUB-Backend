"""
AI 서비스 초기 데이터 마이그레이션 스크립트

이 스크립트는 목업 데이터를 PostgreSQL 데이터베이스에 마이그레이션합니다.
"""

import asyncio
import sys
import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

# 상위 디렉토리를 모듈 검색 경로에 추가
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.models.service import AIService
from app.db import DATABASE_URL

# 목업 AI 서비스 데이터
SERVICE_DATA = [
    {
        "title": "AI 번역기",
        "description": "100개 이상의 언어를 지원하는 고정밀 AI 번역 서비스입니다.",
        "thumbnail": "/images/services/translator.jpg",
        "path": "/services/translation",
        "features": [
            "실시간 번역 지원",
            "전문 분야별 특화 번역",
            "문맥을 이해하는 자연스러운 번역",
            "음성 번역 지원"
        ],
        "detail_content": """
# AI 번역기

AIHub의 AI 번역기는 최신 인공지능 기술을 활용하여 100개 이상의 언어를 지원하는 고정밀 번역 서비스입니다.

## 주요 기능

- **실시간 번역**: 텍스트를 입력하는 즉시 번역 결과를 확인할 수 있습니다.
- **전문 분야별 특화 번역**: 의학, 법률, IT, 금융 등 다양한 전문 분야에 특화된 번역을 제공합니다.
- **문맥 이해**: 단순한 단어 대 단어 번역이 아닌, 문맥을 이해하는 자연스러운 번역을 제공합니다.
- **음성 번역**: 음성을 텍스트로 변환한 후 번역하거나, 번역된 텍스트를 음성으로 출력할 수 있습니다.

## 기술적 특징

AIHub의 번역 엔진은 최신 트랜스포머 기반 신경망을 사용하여 개발되었으며, 수십억 개의 문장으로 학습되었습니다. 특히 문맥 이해와 자연스러운 표현에 중점을 두어 기계 번역의 한계를 극복했습니다.
        """,
        "use_cases": """
## 활용 사례

### 비즈니스 활용

- **글로벌 마케팅**: 마케팅 자료를 다양한 언어로 번역하여 글로벌 시장에 진출할 수 있습니다.
- **국제 비즈니스**: 계약서, 제안서 등 비즈니스 문서를 신속하게 번역하여 국제 협상을 원활하게 진행할 수 있습니다.
- **고객 지원**: 다국어 고객 지원을 통해 글로벌 고객의 만족도를 높일 수 있습니다.

### 개인 활용

- **여행**: 해외 여행 시 현지 언어를 번역하여 의사소통을 원활하게 할 수 있습니다.
- **학습**: 외국어 학습 시 참고 자료로 활용할 수 있습니다.
- **콘텐츠 소비**: 외국어로 된 기사, 책, 영상 등의 콘텐츠를 번역하여 소비할 수 있습니다.
        """,
        "pricing_info": """
## 가격 정책

### 무료 플랜
- 일일 5,000자 번역 제한
- 기본 언어 지원 (50개 언어)
- 일반 번역 기능

### 프로 플랜 - 월 19,900원
- 일일 50,000자 번역
- 모든 언어 지원 (100+ 언어)
- 전문 분야 번역 기능
- 음성 번역 기능

### 비즈니스 플랜 - 월 99,900원
- 무제한 번역
- 모든 언어 및 기능 지원
- API 액세스
- 전용 고객 지원
        """,
        "api_docs": """
## API 문서

### 기본 엔드포인트
```
POST https://api.aihub.com/v1/translate
```

### 요청 파라미터
```json
{
  "text": "번역할 텍스트",
  "source_lang": "ko",
  "target_lang": "en",
  "domain": "general" // 선택 사항: general, medical, legal, technical
}
```

### 응답 예시
```json
{
  "translated_text": "Text to be translated",
  "detected_lang": "ko",
  "confidence": 0.98
}
```

### 인증
모든 API 요청에는 API 키가 필요합니다. API 키는 헤더에 다음과 같이 포함해야 합니다:
```
Authorization: Bearer YOUR_API_KEY
```
        """
    },
    {
        "title": "AI 이미지 생성기",
        "description": "텍스트 설명만으로 다양한 스타일의 이미지를 생성하는 서비스입니다.",
        "thumbnail": "/images/services/image-generator.jpg",
        "path": "/services/image-generator",
        "features": [
            "텍스트 프롬프트 기반 이미지 생성",
            "다양한 아트 스타일 지원",
            "고해상도 이미지 출력",
            "이미지 편집 및 변형"
        ],
        "detail_content": """
# AI 이미지 생성기

AIHub의 AI 이미지 생성기는 텍스트 설명만으로 다양한 스타일의 이미지를 생성하는 최첨단 서비스입니다.

## 주요 기능

- **텍스트 프롬프트 기반 이미지 생성**: 원하는 이미지를 텍스트로 설명하면 AI가 이를 시각화합니다.
- **다양한 아트 스타일**: 사실적인 사진부터 일러스트, 유화, 수채화 등 다양한 스타일의 이미지를 생성할 수 있습니다.
- **고해상도 이미지 출력**: 최대 4K 해상도의 고품질 이미지를 생성합니다.
- **이미지 편집 및 변형**: 기존 이미지를 기반으로 편집하거나 스타일을 변경할 수 있습니다.

## 기술적 특징

최신 디퓨전 모델과 GAN 기술을 결합하여 개발된 AIHub의 이미지 생성 엔진은 수십억 개의 이미지로 학습되었으며, 텍스트와 이미지의 관계를 깊이 이해하여 사용자의 의도에 맞는 이미지를 생성합니다.
        """,
        "use_cases": """
## 활용 사례

### 비즈니스 활용

- **마케팅 콘텐츠**: 광고, 소셜 미디어, 웹사이트 등을 위한 독특한 이미지를 생성할 수 있습니다.
- **제품 디자인**: 제품 컨셉 디자인을 빠르게 시각화할 수 있습니다.
- **콘텐츠 제작**: 출판, 게임, 영상 등 다양한 콘텐츠 제작에 활용할 수 있습니다.

### 개인 활용

- **창작 활동**: 아이디어를 시각화하여 창작 활동에 활용할 수 있습니다.
- **소셜 미디어**: 개인 소셜 미디어 계정을 위한 독특한 이미지를 생성할 수 있습니다.
- **취미 활동**: 다양한 스타일의 이미지를 생성하여 취미 활동을 즐길 수 있습니다.
        """,
        "pricing_info": """
## 가격 정책

### 무료 플랜
- 일일 5회 이미지 생성
- 기본 해상도 (512x512)
- 기본 스타일 옵션

### 크리에이터 플랜 - 월 29,900원
- 일일 50회 이미지 생성
- 고해상도 지원 (최대 2048x2048)
- 모든 스타일 옵션
- 이미지 편집 기능

### 프로페셔널 플랜 - 월 99,900원
- 일일 200회 이미지 생성
- 최대 해상도 (4K)
- 모든 기능 지원
- 상업적 사용 라이센스
- API 액세스
        """,
        "api_docs": """
## API 문서

### 기본 엔드포인트
```
POST https://api.aihub.com/v1/generate-image
```

### 요청 파라미터
```json
{
  "prompt": "이미지에 대한 설명",
  "style": "realistic", // realistic, anime, oil-painting, watercolor, etc.
  "resolution": "1024x1024",
  "negative_prompt": "원하지 않는 요소에 대한 설명" // 선택 사항
}
```

### 응답 예시
```json
{
  "image_url": "https://storage.aihub.com/generated/abc123.png",
  "generation_id": "gen_abc123",
  "prompt": "이미지에 대한 설명"
}
```

### 인증
모든 API 요청에는 API 키가 필요합니다. API 키는 헤더에 다음과 같이 포함해야 합니다:
```
Authorization: Bearer YOUR_API_KEY
```
        """
    },
    {
        "title": "AI 음성 인식",
        "description": "다양한 환경에서도 정확하게 음성을 인식하고 텍스트로 변환하는 서비스입니다.",
        "thumbnail": "/images/services/voice-recognition.jpg",
        "path": "/services/voice-recognition",
        "features": [
            "실시간 음성 인식",
            "다국어 지원",
            "배경 소음에 강한 인식률",
            "화자 구분 기능"
        ],
        "detail_content": """
# AI 음성 인식

AIHub의 AI 음성 인식 서비스는 다양한 환경에서도 정확하게 음성을 인식하고 텍스트로 변환하는 첨단 기술을 제공합니다.

## 주요 기능

- **실시간 음성 인식**: 음성을 실시간으로 텍스트로 변환합니다.
- **다국어 지원**: 한국어, 영어, 중국어, 일본어 등 30개 이상의 언어를 지원합니다.
- **배경 소음에 강한 인식률**: 소음이 있는 환경에서도 높은 정확도로 음성을 인식합니다.
- **화자 구분 기능**: 여러 화자의 대화를 구분하여 텍스트로 변환할 수 있습니다.

## 기술적 특징

AIHub의 음성 인식 엔진은 딥러닝 기반의 음향 모델과 언어 모델을 결합하여 개발되었으며, 수만 시간의 음성 데이터로 학습되었습니다. 특히 한국어 음성 인식에 최적화되어 있어 높은 정확도를 제공합니다.
        """,
        "use_cases": """
## 활용 사례

### 비즈니스 활용

- **회의록 작성**: 회의 내용을 자동으로 텍스트로 변환하여 회의록을 작성할 수 있습니다.
- **고객 상담**: 고객 상담 내용을 텍스트로 변환하여 분석하고 개선점을 찾을 수 있습니다.
- **콘텐츠 제작**: 인터뷰, 강의 등의 음성 콘텐츠를 텍스트로 변환하여 활용할 수 있습니다.

### 개인 활용

- **메모**: 음성으로 메모를 남기고 텍스트로 저장할 수 있습니다.
- **학습**: 강의, 세미나 등의 내용을 텍스트로 변환하여 학습 자료로 활용할 수 있습니다.
- **접근성 향상**: 청각 장애인을 위한 실시간 자막 생성에 활용할 수 있습니다.
        """,
        "pricing_info": """
## 가격 정책

### 무료 플랜
- 월 60분 음성 인식
- 기본 언어 지원 (한국어, 영어)
- 기본 정확도

### 프로 플랜 - 월 19,900원
- 월 10시간 음성 인식
- 모든 언어 지원 (30+ 언어)
- 향상된 정확도
- 화자 구분 기능

### 비즈니스 플랜 - 월 99,900원
- 월 100시간 음성 인식
- 모든 기능 지원
- 최고 정확도
- API 액세스
- 전용 고객 지원
        """,
        "api_docs": """
## API 문서

### 기본 엔드포인트
```
POST https://api.aihub.com/v1/speech-to-text
```

### 요청 파라미터
```json
{
  "audio_file": "[base64 encoded audio file]",
  "language": "ko-KR",
  "speaker_diarization": true, // 선택 사항: 화자 구분 기능
  "audio_format": "wav" // wav, mp3, etc.
}
```

### 응답 예시
```json
{
  "text": "인식된 텍스트 내용",
  "segments": [
    {
      "speaker": "speaker_1",
      "text": "첫 번째 화자의 발화 내용",
      "start_time": 0.0,
      "end_time": 2.5
    },
    {
      "speaker": "speaker_2",
      "text": "두 번째 화자의 발화 내용",
      "start_time": 2.8,
      "end_time": 5.2
    }
  ],
  "confidence": 0.95
}
```

### 인증
모든 API 요청에는 API 키가 필요합니다. API 키는 헤더에 다음과 같이 포함해야 합니다:
```
Authorization: Bearer YOUR_API_KEY
```
        """
    },
    {
        "title": "AI 텍스트 요약",
        "description": "긴 문서나 기사를 핵심 내용만 추출하여 요약해주는 서비스입니다.",
        "thumbnail": "/images/services/text-summarizer.jpg",
        "path": "/services/text-summarizer",
        "features": [
            "문서 자동 요약",
            "주요 키워드 추출",
            "사용자 지정 요약 길이",
            "다양한 문서 형식 지원"
        ],
        "detail_content": """
# AI 텍스트 요약

AIHub의 AI 텍스트 요약 서비스는 긴 문서나 기사를 핵심 내용만 추출하여 요약해주는 서비스입니다.

## 주요 기능

- **문서 자동 요약**: 긴 문서를 핵심 내용만 추출하여 요약합니다.
- **주요 키워드 추출**: 문서에서 중요한 키워드를 추출하여 제공합니다.
- **사용자 지정 요약 길이**: 요약 길이를 사용자가 지정할 수 있습니다.
- **다양한 문서 형식 지원**: PDF, Word, 웹페이지 등 다양한 형식의 문서를 지원합니다.

## 기술적 특징

AIHub의 텍스트 요약 엔진은 최신 자연어 처리 기술을 활용하여 개발되었으며, 문서의 구조와 의미를 이해하여 핵심 내용을 추출합니다. 추출적 요약과 생성적 요약 두 가지 방식을 모두 지원하여 사용자의 필요에 맞게 선택할 수 있습니다.
        """,
        "use_cases": """
## 활용 사례

### 비즈니스 활용

- **정보 분석**: 대량의 문서를 빠르게 분석하여 핵심 정보를 파악할 수 있습니다.
- **보고서 작성**: 긴 보고서를 요약하여 핵심 내용만 전달할 수 있습니다.
- **뉴스 모니터링**: 다양한 뉴스 기사를 요약하여 트렌드를 파악할 수 있습니다.

### 개인 활용

- **학습 효율 향상**: 학습 자료를 요약하여 핵심 내용을 빠르게 파악할 수 있습니다.
- **정보 소비**: 긴 기사나 블로그 포스트를 요약하여 시간을 절약할 수 있습니다.
- **연구 지원**: 학술 논문을 요약하여 연구에 활용할 수 있습니다.
        """,
        "pricing_info": """
## 가격 정책

### 무료 플랜
- 일일 5회 요약
- 최대 3,000자 문서
- 기본 요약 기능

### 프로 플랜 - 월 19,900원
- 일일 50회 요약
- 최대 10,000자 문서
- 고급 요약 기능
- 키워드 추출 기능

### 비즈니스 플랜 - 월 79,900원
- 일일 200회 요약
- 무제한 문서 길이
- 모든 기능 지원
- API 액세스
- 전용 고객 지원
        """,
        "api_docs": """
## API 문서

### 기본 엔드포인트
```
POST https://api.aihub.com/v1/summarize
```

### 요청 파라미터
```json
{
  "text": "요약할 텍스트 내용",
  "max_length": 200, // 요약 결과의 최대 길이
  "min_length": 50, // 요약 결과의 최소 길이
  "summary_type": "extractive" // extractive 또는 abstractive
}
```

### 응답 예시
```json
{
  "summary": "요약된 텍스트 내용",
  "keywords": ["키워드1", "키워드2", "키워드3"],
  "original_length": 1500,
  "summary_length": 150
}
```

### 인증
모든 API 요청에는 API 키가 필요합니다. API 키는 헤더에 다음과 같이 포함해야 합니다:
```
Authorization: Bearer YOUR_API_KEY
```
        """
    },
    {
        "title": "AI 코드 어시스턴트",
        "description": "개발자를 위한 코드 자동 완성 및 추천 서비스입니다.",
        "thumbnail": "/images/services/code-assistant.jpg",
        "path": "/services/code-assistant",
        "features": [
            "실시간 코드 자동 완성",
            "버그 감지 및 수정 제안",
            "다양한 프로그래밍 언어 지원",
            "코드 최적화 제안"
        ],
        "detail_content": """
# AI 코드 어시스턴트

AIHub의 AI 코드 어시스턴트는 개발자를 위한 코드 자동 완성 및 추천 서비스입니다.

## 주요 기능

- **실시간 코드 자동 완성**: 코드를 작성하는 동안 실시간으로 자동 완성을 제공합니다.
- **버그 감지 및 수정 제안**: 코드의 버그를 감지하고 수정 방법을 제안합니다.
- **다양한 프로그래밍 언어 지원**: Python, JavaScript, Java, C++, Go 등 30개 이상의 프로그래밍 언어를 지원합니다.
- **코드 최적화 제안**: 코드의 성능과 가독성을 향상시키기 위한 최적화 방법을 제안합니다.

## 기술적 특징

AIHub의 코드 어시스턴트는 대규모 코드 데이터셋으로 학습된 최신 AI 모델을 사용하여 개발되었으며, 코드의 구조와 패턴을 이해하여 정확한 자동 완성과 추천을 제공합니다. 또한 지속적인 학습을 통해 최신 코딩 트렌드와 패턴을 반영합니다.
        """,
        "use_cases": """
## 활용 사례

### 개발자 활용

- **코딩 생산성 향상**: 코드 자동 완성을 통해 코딩 속도를 향상시킬 수 있습니다.
- **버그 감소**: 코드 작성 단계에서 버그를 감지하고 수정하여 디버깅 시간을 줄일 수 있습니다.
- **코드 품질 향상**: 최적화 제안을 통해 코드의 품질을 향상시킬 수 있습니다.

### 기업 활용

- **개발 비용 절감**: 개발자의 생산성 향상을 통해 개발 비용을 절감할 수 있습니다.
- **코드 표준화**: 일관된 코딩 스타일과 패턴을 적용하여 코드 표준화를 촉진할 수 있습니다.
- **신규 개발자 온보딩**: 신규 개발자가 코드베이스를 빠르게 이해하고 적응할 수 있도록 지원합니다.
        """,
        "pricing_info": """
## 가격 정책

### 무료 플랜
- 기본 코드 자동 완성
- 5개 프로그래밍 언어 지원
- 개인 사용자 전용

### 프로 플랜 - 월 29,900원
- 고급 코드 자동 완성
- 모든 프로그래밍 언어 지원
- 버그 감지 및 수정 제안
- 개인 및 소규모 팀 사용

### 엔터프라이즈 플랜 - 문의
- 모든 기능 지원
- 사내 코드베이스 학습
- 팀 협업 기능
- 전용 고객 지원
- 대규모 팀 사용
        """,
        "api_docs": """
## API 문서

### 기본 엔드포인트
```
POST https://api.aihub.com/v1/code-complete
```

### 요청 파라미터
```json
{
  "code": "현재 작성 중인 코드",
  "language": "python", // python, javascript, java, etc.
  "context": "추가적인 코드 컨텍스트", // 선택 사항
  "max_suggestions": 5 // 최대 제안 수
}
```

### 응답 예시
```json
{
  "suggestions": [
    {
      "completion": "def calculate_average(numbers):\\n    return sum(numbers) / len(numbers)",
      "confidence": 0.95
    },
    {
      "completion": "def calculate_average(numbers):\\n    if not numbers:\\n        return 0\\n    return sum(numbers) / len(numbers)",
      "confidence": 0.85
    }
  ],
  "issues": [
    {
      "type": "warning",
      "message": "Division by zero possible if numbers is empty",
      "line": 2,
      "column": 12
    }
  ]
}
```

### 인증
모든 API 요청에는 API 키가 필요합니다. API 키는 헤더에 다음과 같이 포함해야 합니다:
```
Authorization: Bearer YOUR_API_KEY
```
        """
    }
]

async def seed_services():
    """AI 서비스 데이터 시드 함수"""
    # 비동기 엔진 생성
    engine = create_async_engine(DATABASE_URL, echo=True)
    
    # 비동기 세션 생성
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    
    async with async_session() as session:
        # 기존 데이터 확인
        from sqlalchemy import select, func
        result = await session.execute(select(func.count()).select_from(AIService))
        count = result.scalar()
        
        if count > 0:
            print(f"이미 {count}개의 AI 서비스 데이터가 존재합니다. 시드 작업을 건너뜁니다.")
            return
        
        # AI 서비스 데이터 추가
        for data in SERVICE_DATA:
            service = AIService(
                title=data["title"],
                description=data["description"],
                thumbnail=data["thumbnail"],
                path=data["path"],
                features=data["features"],
                detail_content=data["detail_content"],
                use_cases=data["use_cases"],
                pricing_info=data["pricing_info"],
                api_docs=data["api_docs"]
            )
            session.add(service)
        
        # 변경사항 커밋
        await session.commit()
        print(f"{len(SERVICE_DATA)}개의 AI 서비스 데이터가 성공적으로 추가되었습니다.")

if __name__ == "__main__":
    asyncio.run(seed_services())

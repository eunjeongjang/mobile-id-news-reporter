## Context

현재 모바일신분증 관련 뉴스를 담당자가 직접 포털사이트에서 검색·취합하는 수작업 프로세스가 존재한다. 본 기능은 이를 자동화하여 Python 스크립트 하나로 뉴스 수집 → 정리 → 이메일 발송까지 파이프라인을 완성한다.

실행 환경: Python 3.9+, 별도 서버 없이 로컬 또는 cron으로 구동 가능.

## Goals / Non-Goals

**Goals:**
- 네이버 뉴스 검색(RSS 또는 Open API)으로 "모바일신분증" 키워드 기사 수집
- 기사 목록을 제목·요약·URL·발행일 형태로 정리
- HTML 형식의 뉴스 리포트를 이메일로 발송
- 환경변수(`.env`)로 API 키·이메일 자격증명 관리
- CLI 진입점 제공 (`python main.py` 또는 `python -m reporter`)

**Non-Goals:**
- 기사 본문 전문 크롤링 및 AI 요약 (향후 확장 가능)
- 다음(Daum) 등 타 포털 지원 (MVP 범위 외)
- 웹 UI 또는 대시보드 제공
- 데이터베이스 저장 및 중복 기사 필터링 (MVP 범위 외)

## Decisions

### 1. 뉴스 수집 방식: 네이버 검색 Open API

**결정**: 네이버 검색 Open API (`https://openapi.naver.com/v1/search/news.json`) 사용.

**이유**: 
- RSS 크롤링 대비 안정적이고 robots.txt 준수
- JSON 응답으로 파싱 불필요, 제목·요약·URL·날짜 구조화 제공
- 무료 쿼터(일 25,000건) 내에서 충분

**대안 고려**: BeautifulSoup 직접 크롤링 → 포털 DOM 변경 시 깨질 위험, 차단 가능성 존재.

### 2. 이메일 발송: smtplib (Gmail SMTP)

**결정**: Python 표준 라이브러리 `smtplib` + `email.mime` 사용, Gmail SMTP(`smtp.gmail.com:587`) 기본 설정.

**이유**: 
- 외부 의존성 최소화
- Gmail App Password로 간단히 인증 가능
- 다른 SMTP 서버로도 환경변수만 변경하면 교체 가능

**대안 고려**: `yagmail` → 편리하지만 추가 의존성. `SendGrid` → 무료 한도 존재하나 API 키 별도 발급 필요.

### 3. 설정 관리: python-dotenv + 환경변수

**결정**: `.env` 파일과 `python-dotenv` 라이브러리로 민감 설정 관리.

**이유**: 코드에 자격증명이 노출되지 않으며, CI/CD 환경변수와도 호환.

### 4. 프로젝트 구조

```
mobile-id-news-reporter/
├── main.py              # CLI 진입점
├── reporter/
│   ├── __init__.py
│   ├── fetcher.py       # 뉴스 수집 (news-fetcher)
│   ├── formatter.py     # 뉴스 정리·HTML 변환 (news-formatter)
│   └── emailer.py       # 이메일 발송 (email-reporter)
├── .env.example
├── requirements.txt
└── README.md
```

## Risks / Trade-offs

- **[Risk] 네이버 API 쿼터 초과** → 일일 실행 횟수를 제한하고 응답 오류 시 명확한 메시지 출력으로 미티게이션
- **[Risk] Gmail 보안 정책 변경** → SMTP 호스트/포트를 환경변수로 분리하여 다른 SMTP로 즉시 전환 가능
- **[Trade-off] 기사 중복 미필터링** → MVP에서는 매 실행 시 최신 기사를 그대로 발송. 중복 이슈가 생기면 sqlite로 seen 목록 관리 확장
- **[Risk] 환경변수 미설정 시 실행 실패** → 시작 시 필수 환경변수 존재 여부를 검사하고 누락 항목을 명시하는 오류 메시지 제공

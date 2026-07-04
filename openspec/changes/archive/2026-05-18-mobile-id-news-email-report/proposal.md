## Why

모바일신분증 관련 최신 뉴스를 수동으로 검색하고 취합하는 작업에 시간이 소요된다. 포털사이트에서 자동으로 뉴스를 수집하고 이메일로 정리해 보고함으로써 담당자가 신속하게 동향을 파악할 수 있도록 한다.

## What Changes

- 네이버 뉴스 검색 API(또는 크롤링)를 통해 "모바일신분증" 키워드 뉴스 수집 기능 추가
- 수집된 뉴스를 날짜·중요도 기준으로 정리하는 요약 기능 추가
- 정리된 뉴스 리포트를 HTML 이메일로 발송하는 기능 추가
- CLI 또는 스케줄러로 실행 가능한 진입점(entry point) 추가

## Capabilities

### New Capabilities

- `news-fetcher`: 포털사이트(네이버 뉴스)에서 키워드 기반 뉴스 기사를 수집하고 파싱하는 기능
- `news-formatter`: 수집된 뉴스 목록을 제목·요약·링크·날짜로 구조화하고 HTML 리포트로 변환하는 기능
- `email-reporter`: 생성된 HTML 리포트를 SMTP를 통해 지정 수신자에게 이메일로 발송하는 기능

### Modified Capabilities

## Impact

- 신규 Python 스크립트 (src/ 또는 프로젝트 루트)
- 외부 의존성: `requests`, `beautifulsoup4` (크롤링) 또는 Naver Search API 사용 시 `requests` 만 필요
- 이메일 발송: Python 표준 라이브러리 `smtplib` + `email` 사용 (또는 `yagmail`)
- 설정값(API 키, 이메일 계정, 수신자 주소)은 환경변수 또는 `.env` 파일로 관리
- 기존 코드에 대한 영향 없음 (신규 기능)

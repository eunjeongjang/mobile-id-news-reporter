## 1. 프로젝트 초기 설정

- [x] 1.1 프로젝트 디렉터리 구조 생성 (`reporter/` 패키지 및 `main.py`)
- [x] 1.2 `requirements.txt` 작성 (`requests`, `python-dotenv`, `beautifulsoup4`)
- [x] 1.3 `.env.example` 파일 작성 (필수 환경변수 항목 명시)
- [x] 1.4 `README.md` 작성 (설치 방법, 환경변수 설정, 실행 방법 안내)

## 2. 뉴스 수집 모듈 (news-fetcher)

- [x] 2.1 `reporter/fetcher.py` 생성 및 `fetch_news(keyword, count)` 함수 구현
- [x] 2.2 네이버 검색 Open API 호출 로직 구현 (헤더: X-Naver-Client-Id, X-Naver-Client-Secret)
- [x] 2.3 API 응답 파싱하여 `{title, description, link, pub_date}` dict 리스트 반환
- [x] 2.4 환경변수(`NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET`) 미설정 시 `EnvironmentError` 처리
- [x] 2.5 HTTP 비정상 응답(non-200) 처리 및 오류 메시지 포함 예외 발생

## 3. 뉴스 정리·HTML 변환 모듈 (news-formatter)

- [x] 3.1 `reporter/formatter.py` 생성 및 `normalize_articles(articles)` 함수 구현
- [x] 3.2 제목·설명에서 HTML 태그 제거 (`re` 또는 `BeautifulSoup` 활용)
- [x] 3.3 RFC 822 날짜 문자열을 "YYYY년 M월 D일" 형식으로 변환
- [x] 3.4 `build_html_report(articles)` 함수 구현 (스타일 포함 HTML 이메일 본문 생성)
- [x] 3.5 기사 없을 때 "수집된 뉴스가 없습니다." 메시지 포함 처리
- [x] 3.6 `build_plain_text_report(articles)` 함수 구현 ("[날짜] 제목 - URL" 형식)

## 4. 이메일 발송 모듈 (email-reporter)

- [x] 4.1 `reporter/emailer.py` 생성 및 `send_report(html_body, plain_body)` 함수 구현
- [x] 4.2 필수 환경변수(`EMAIL_FROM`, `EMAIL_PASSWORD`, `EMAIL_TO`, `SMTP_HOST`, `SMTP_PORT`) 검증 로직 구현
- [x] 4.3 `smtplib.SMTP` + STARTTLS로 Gmail SMTP 연결 및 발송 구현
- [x] 4.4 `EMAIL_TO` 쉼표 구분 다중 수신자 파싱 처리
- [x] 4.5 이메일 제목을 "[모바일신분증 뉴스] YYYY년 M월 D일" 형식으로 설정
- [x] 4.6 SMTP 연결 실패 시 명확한 예외 메시지 처리

## 5. CLI 진입점 통합

- [x] 5.1 `main.py` 작성: fetcher → formatter → emailer 파이프라인 연결
- [x] 5.2 `python-dotenv`로 `.env` 자동 로드 처리
- [x] 5.3 실행 결과(수집 기사 수, 발송 완료 여부) 콘솔 출력
- [x] 5.4 전체 파이프라인 수동 실행 테스트 (실제 API 키 및 이메일 계정으로 검증)

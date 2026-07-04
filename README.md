# 모바일신분증 뉴스 이메일 리포터

Google News RSS로 "모바일신분증" 관련 최신 뉴스를 수집하고 HTML 이메일로 자동 발송합니다.
API 키 없이 바로 사용 가능합니다.

## 설치

```bash
pip install -r requirements.txt
```

## 환경변수 설정

`.env.example`을 복사하여 `.env` 파일을 생성하고 값을 채웁니다.

```bash
cp .env.example .env
```

| 변수명 | 필수 | 설명 |
|--------|------|------|
| `EMAIL_FROM` | 필수 | 발신 이메일 주소 |
| `EMAIL_PASSWORD` | 필수 | 발신 이메일 앱 비밀번호 |
| `EMAIL_TO` | 필수 | 수신 이메일 주소 (쉼표로 여러 명 가능) |
| `SMTP_HOST` | 선택 | SMTP 서버 주소 (기본: `smtp.gmail.com`) |
| `SMTP_PORT` | 선택 | SMTP 포트 (기본: `587`) |
| `NEWS_KEYWORD` | 선택 | 검색 키워드 (기본: `모바일신분증`) |
| `NEWS_COUNT` | 선택 | 수집할 기사 수 (기본: `20`, 최대: `100`) |

### Gmail 앱 비밀번호 설정

1. Google 계정 → 보안 → 2단계 인증 활성화
2. 앱 비밀번호 생성 (앱: 메일, 기기: 기타)
3. 생성된 16자리 비밀번호를 `EMAIL_PASSWORD`에 입력

## 실행

```bash
python3 main.py
```

## 자동 실행 (cron 예시)

매일 오전 9시에 실행:

```
0 9 * * * cd /path/to/project && python3 main.py >> /var/log/news-reporter.log 2>&1
```

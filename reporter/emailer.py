import os
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def _validate_env() -> dict:
    required = ["EMAIL_FROM", "EMAIL_PASSWORD", "EMAIL_TO"]
    missing = [k for k in required if not os.environ.get(k)]
    if missing:
        raise EnvironmentError(f"필수 환경변수가 설정되지 않았습니다: {', '.join(missing)}")

    return {
        "from": os.environ["EMAIL_FROM"],
        "password": os.environ["EMAIL_PASSWORD"],
        "to": [addr.strip() for addr in os.environ["EMAIL_TO"].split(",") if addr.strip()],
        "smtp_host": os.environ.get("SMTP_HOST", "smtp.gmail.com"),
        "smtp_port": int(os.environ.get("SMTP_PORT", "587")),
    }


def _build_subject() -> str:
    now = datetime.now()
    return f"[모바일신분증 뉴스] {now.year}년 {now.month}월 {now.day}일"


def send_report(html_body: str, plain_body: str) -> None:
    cfg = _validate_env()

    msg = MIMEMultipart("alternative")
    msg["Subject"] = _build_subject()
    msg["From"] = cfg["from"]
    msg["To"] = ", ".join(cfg["to"])

    msg.attach(MIMEText(plain_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    try:
        with smtplib.SMTP(cfg["smtp_host"], cfg["smtp_port"]) as server:
            server.ehlo()
            server.starttls()
            server.login(cfg["from"], cfg["password"])
            server.sendmail(cfg["from"], cfg["to"], msg.as_string())
    except smtplib.SMTPException as e:
        raise RuntimeError(f"이메일 발송 실패 ({cfg['smtp_host']}:{cfg['smtp_port']}): {e}") from e
    except OSError as e:
        raise RuntimeError(f"SMTP 서버 연결 실패 ({cfg['smtp_host']}:{cfg['smtp_port']}): {e}") from e

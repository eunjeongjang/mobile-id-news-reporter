import os
from dotenv import load_dotenv

load_dotenv()

from reporter.fetcher import fetch_news
from reporter.formatter import normalize_articles, build_html_report, build_plain_text_report
from reporter.emailer import send_report
from reporter.dedup import filter_new, mark_seen
from reporter.summarizer import summarize_articles


def main():
    keyword = os.environ.get("NEWS_KEYWORD", "모바일신분증")
    count = int(os.environ.get("NEWS_COUNT", "20"))

    print(f"[1/4] 뉴스 수집 중... (키워드: {keyword}, 최대 {count}건)")
    articles = fetch_news(keyword=keyword, count=count)
    print(f"      {len(articles)}건 수집 완료")

    print("[2/4] 중복 제거 중...")
    new_articles = filter_new(articles)
    print(f"      {len(articles) - len(new_articles)}건 중복 제거 → {len(new_articles)}건 신규")

    if not new_articles:
        print("      신규 기사가 없어 발송을 건너뜁니다.")
        return

    print("[3/4] 리포트 생성 중...")
    normalized = normalize_articles(new_articles)
    print("      Claude API로 뉴스 요약 중...")
    summary = summarize_articles(new_articles)
    if summary:
        print("      요약 완료")
    else:
        print("      ANTHROPIC_API_KEY 없음 — 요약 건너뜀")
    html_body = build_html_report(normalized, summary=summary)
    plain_body = build_plain_text_report(normalized)

    print("[4/4] 이메일 발송 중...")
    send_report(html_body, plain_body)
    mark_seen(new_articles)
    print(f"      발송 완료 → {os.environ.get('EMAIL_TO', '')}")


if __name__ == "__main__":
    main()

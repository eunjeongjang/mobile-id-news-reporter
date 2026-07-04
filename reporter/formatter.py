import re
from datetime import datetime
from email.utils import parsedate


def _strip_html(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text)


def _parse_date(rfc822: str) -> str:
    parsed = parsedate(rfc822)
    if not parsed:
        return rfc822
    dt = datetime(*parsed[:6])
    return f"{dt.year}년 {dt.month}월 {dt.day}일"


def normalize_articles(articles: list[dict]) -> list[dict]:
    result = []
    for article in articles:
        result.append({
            "title": _strip_html(article.get("title", "")),
            "description": _strip_html(article.get("description", "")),
            "link": article.get("link", ""),
            "pub_date": article.get("pub_date", ""),
            "pub_date_display": _parse_date(article.get("pub_date", "")),
        })
    return result


def build_html_report(articles: list[dict], summary: str = "") -> str:
    now = datetime.now()
    date_str = f"{now.year}년 {now.month}월 {now.day}일"

    if summary:
        summary_html = f"""
  <div style="background:#f0f7ff; border-left:4px solid #1a73e8; padding:16px 20px; margin-bottom:28px; border-radius:4px;">
    <h3 style="margin:0 0 10px 0; font-size:15px; color:#1a73e8;">이번 주 모바일신분증 뉴스 요약</h3>
    <p style="margin:0; font-size:14px; line-height:1.7; color:#333;">{summary}</p>
  </div>"""
    else:
        summary_html = ""

    if articles:
        items_html = "\n".join(
            f"""
            <div style="margin-bottom:24px; padding:16px; border:1px solid #e0e0e0; border-radius:6px;">
              <h3 style="margin:0 0 6px 0; font-size:15px;">
                <a href="{a['link']}" style="color:#1a73e8; text-decoration:none;">{a['title']}</a>
              </h3>
              <p style="margin:0 0 6px 0; color:#555; font-size:13px;">{a['description']}</p>
              <span style="color:#999; font-size:12px;">{a['pub_date_display']}</span>
            </div>"""
            for a in articles
        )
    else:
        items_html = '<p style="color:#999;">수집된 뉴스가 없습니다.</p>'

    return f"""<!DOCTYPE html>
<html lang="ko">
<head><meta charset="UTF-8"><title>모바일신분증 뉴스 리포트</title></head>
<body style="font-family:sans-serif; max-width:680px; margin:auto; padding:20px; color:#333;">
  <h2 style="border-bottom:2px solid #1a73e8; padding-bottom:8px;">
    모바일신분증 뉴스 리포트
  </h2>
  <p style="color:#777; font-size:13px;">생성일시: {date_str} · 총 {len(articles)}건</p>
  {summary_html}
  {items_html}
  <hr style="border:none; border-top:1px solid #eee; margin-top:32px;">
  <p style="color:#aaa; font-size:11px;">본 메일은 자동 발송되었습니다.</p>
</body>
</html>"""


def build_plain_text_report(articles: list[dict]) -> str:
    if not articles:
        return "수집된 뉴스가 없습니다."
    lines = [f"[{a['pub_date_display']}] {a['title']} - {a['link']}" for a in articles]
    return "\n".join(lines)

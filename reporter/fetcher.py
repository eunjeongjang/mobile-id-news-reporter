import feedparser
from urllib.parse import quote

_GOOGLE_NEWS_RSS = "https://news.google.com/rss/search"


def fetch_news(keyword: str = "모바일신분증", count: int = 20) -> list[dict]:
    count = max(1, min(count, 100))
    url = f"{_GOOGLE_NEWS_RSS}?q={quote(keyword)}&hl=ko&gl=KR&ceid=KR:ko"

    feed = feedparser.parse(url)

    if feed.bozo and not feed.entries:
        raise RuntimeError(f"RSS 피드 파싱 실패: {feed.bozo_exception}")

    return [
        {
            "title": entry.get("title", ""),
            "description": entry.get("summary", ""),
            "link": entry.get("link", ""),
            "pub_date": entry.get("published", ""),
        }
        for entry in feed.entries[:count]
    ]

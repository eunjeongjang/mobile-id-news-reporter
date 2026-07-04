import json
import os
from datetime import datetime, timedelta

_SEEN_FILE = os.path.join(os.path.dirname(__file__), "..", "seen_urls.json")
_KEEP_DAYS = 30


def _load() -> dict:
    try:
        with open(_SEEN_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save(seen: dict) -> None:
    cutoff = (datetime.now() - timedelta(days=_KEEP_DAYS)).isoformat()
    pruned = {url: ts for url, ts in seen.items() if ts >= cutoff}
    with open(_SEEN_FILE, "w", encoding="utf-8") as f:
        json.dump(pruned, f, ensure_ascii=False, indent=2)


def filter_new(articles: list[dict]) -> list[dict]:
    seen = _load()
    return [a for a in articles if a["link"] not in seen]


def mark_seen(articles: list[dict]) -> None:
    seen = _load()
    now = datetime.now().isoformat()
    for a in articles:
        seen[a["link"]] = now
    _save(seen)

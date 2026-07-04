import os
import anthropic


def summarize_articles(articles: list[dict]) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return ""

    article_text = "\n".join(
        f"{i+1}. {a.get('title', '')} — {a.get('description', '')}"
        for i, a in enumerate(articles)
    )

    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system="당신은 뉴스 요약 전문가입니다. 주어진 뉴스 기사들을 간결하게 한국어로 요약합니다.",
        messages=[
            {
                "role": "user",
                "content": (
                    f"아래 모바일신분증 관련 뉴스 {len(articles)}건을 읽고, "
                    "전체 트렌드와 주요 내용을 3~5문장으로 요약해주세요. "
                    "불릿 포인트 없이 자연스러운 문단으로 작성해주세요.\n\n"
                    f"{article_text}"
                ),
            }
        ],
    )

    return response.content[0].text.strip()

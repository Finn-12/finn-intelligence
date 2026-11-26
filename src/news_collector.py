import feedparser
from datetime import datetime, timezone
import json
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

RSS_URL = "https://www.cnbc.com/id/100003114/device/rss/rss.html"


def fetch_news():
    feed = feedparser.parse(RSS_URL)

    status = feed.get("status", 200)

    if status >= 400:
        raise RuntimeError(f"HTTP error: {status}")

    articles = []

    for entry in feed.entries:
        article = {
            "title": entry.get("title", ""),
            "source": "CNBC",
            "published_at": entry.get("published", ""),
            "url": entry.get("link", ""),
            "summary": entry.get("summary", ""),
            "collected_at": datetime.now(timezone.utc).isoformat()
        }

        articles.append(article)

    return articles

def deduplicate_articles(articles):
    seen_urls = set()
    unique_articles = []

    for article in articles:
        url = article.get("url")

        if url and url not in seen_urls:
            seen_urls.add(url)
            unique_articles.append(article)

    return unique_articles

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "news.json"


def load_articles():
    if not DATA_PATH.exists():
        return []

    with DATA_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_articles(articles):
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    with DATA_PATH.open("w", encoding="utf-8") as file:
        json.dump(
            articles,
            file,
            indent=4,
            ensure_ascii=False
        )

def main():
    existing_articles = load_articles()
    new_articles = fetch_news()

    all_articles = existing_articles + new_articles
    unique_articles = deduplicate_articles(all_articles)

    save_articles(unique_articles)

    logger.info("Existing articles: %s", len(existing_articles))
    logger.info("Fetched articles: %s", len(new_articles))
    logger.info("Total stored articles: %s", len(unique_articles))


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    try:
        main()
    except Exception as error:
        logger.error("Collection failed: %s", error)
        raise SystemExit(1)
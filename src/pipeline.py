import json
import logging

from pathlib import Path
from collections import Counter

from src.news_collector import load_articles
from src.event_classifier import classify_article

logger = logging.getLogger(__name__)

OUTPUT_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "classified_news.json"
)

def classify_articles(articles: list) -> list:
    """Classify a collection of financial articles."""

    classified_articles = []

    for article in articles:
        classified = classify_article(article)
        classified_articles.append(classified)

    return classified_articles

def save_classified_articles(articles: list):
    """Save enriched financial news."""

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with OUTPUT_PATH.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            articles,
            file,
            indent=4,
            ensure_ascii=False
        )

    logger.info(
        "Saved %s classified articles",
        len(articles)
    )

def generate_statistics(articles: list) -> dict:
    """Summarize financial event distribution."""

    event_counts = Counter(
        article["event_type"]
        for article in articles
    )

    total = len(articles)

    classified = total - event_counts.get("OTHER", 0)

    return {
        "total_articles": total,
        "classified_articles": classified,
        "unclassified_articles": total - classified,
        "classification_rate": (
            round(classified / total * 100, 2)
            if total else 0
        ),
        "event_distribution": dict(event_counts)
    }
def run_pipeline():
    """Execute the financial classification pipeline."""

    logger.info("Starting classification pipeline")

    articles = load_articles()

    logger.info(
        "Loaded %s articles",
        len(articles)
    )

    classified_articles = classify_articles(articles)

    save_classified_articles(classified_articles)

    statistics = generate_statistics(
        classified_articles
    )

    print("\nFINN INTELLIGENCE — PIPELINE REPORT")
    print("=" * 45)

    print(json.dumps(statistics, indent=4))

    return statistics


if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    run_pipeline()
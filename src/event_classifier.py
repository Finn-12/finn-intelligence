import re
import logging

logger = logging.getLogger(__name__)

EVENT_RULES = {
    "IPO": [
        "ipo",
        "initial public offering",
        "go public",
        "public listing"
    ],
    "M_AND_A": [
        "acquires",
        "acquisition",
        "merger",
        "takeover",
        "buyout"
    ],
    "EARNINGS": [
        "earnings",
        "quarterly results",
        "revenue",
        "profit",
        "earnings surprise"
    ],
    "MONETARY_POLICY": [
        "interest rate",
        "rate cut",
        "rate hike",
        "federal reserve",
        "central bank"
    ],
    "CYBERSECURITY": [
        "cyberattack",
        "data breach",
        "ransomware",
        "outage"
    ],
    "REGULATORY": [
        "regulation",
        "antitrust",
        "restrictions",
        "regulatory approval"
    ],
    "GEOPOLITICAL": [
        "tariff",
        "tariffs",
        "sanctions",
        "trade war",
        "geopolitical tensions"
    ],
    "MANAGEMENT": [
        "resignation",
        "steps down",
        "new ceo",
        "ceo departure"
    ],
    "TECHNOLOGY": [
        "ai model",
        "artificial intelligence",
        "chip launch",
        "product launch"
    ]
}

def normalize_text(text: str) -> str:
    """Normalize raw text for classification."""

    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def classify_event(text: str) -> dict:
    """Classify financial news using keyword rules."""

    normalized_text = normalize_text(text)
    candidates = []

    for category, keywords in EVENT_RULES.items():

        matched_keywords = []

        for keyword in keywords:
            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, normalized_text):
                matched_keywords.append(keyword)

        if matched_keywords:
            candidates.append({
                "event_type": category,
                "matched_keywords": matched_keywords,
                "rule_score": len(matched_keywords)
            })

    if not candidates:
        return {
            "event_type": "OTHER",
            "matched_keywords": [],
            "rule_score": 0
        }

    candidates.sort(
        key=lambda item: item["rule_score"],
        reverse=True
    )

    return candidates[0]

def classify_article(article: dict) -> dict:
    """Enrich a financial article with event metadata."""

    title = article.get("title") or ""
    summary = article.get("summary") or ""

    text = f"{title} {summary}"

    classification = classify_event(text)

    return {
        **article,
        **classification
    }
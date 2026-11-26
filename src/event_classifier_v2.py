import re

from src.event_classifier import (
    EVENT_RULES,
    normalize_text
)

WEIGHTED_RULES = {
    category: {
        keyword: 1.0
        for keyword in keywords
    }
    for category, keywords in EVENT_RULES.items()
}

WEIGHTED_RULES["IPO"].update({
    "initial public offering": 5,
    "ipo": 4,
    "public listing": 4,
    "go public": 4,
    "listing prospectus": 5
})

WEIGHTED_RULES["EARNINGS"].update({
    "earnings surprise": 5,
    "quarterly results": 4,
    "earnings": 3,
    "revenue": 1,
    "profit": 1,
    "analyst expectations": 3,
    "earnings guidance": 4,
    "profit warning": 4
})

WEIGHTED_RULES["M_AND_A"].update({
    "merger": 5,
    "acquisition": 5,
    "acquires": 4,
    "takeover": 4,
    "buyout": 4
})

WEIGHTED_RULES["CYBERSECURITY"].update({
    "data breach": 5,
    "cyberattack": 5,
    "ransomware": 5,
    "hackers": 3,
    "stolen customer data": 4,
    "outage": 1
})

WEIGHTED_RULES["MONETARY_POLICY"].update({
    "rate cut": 5,
    "rate hike": 5,
    "interest rate": 3,
    "central bank": 3,
    "borrowing costs": 2
})

WEIGHTED_RULES["GEOPOLITICAL"].update({
    "tariff": 4,
    "tariffs": 4,
    "sanctions": 4,
    "trade war": 5
})

def classify_event_v2(text: str) -> dict:

    normalized = normalize_text(text)

    candidates = []

    for category, rules in WEIGHTED_RULES.items():

        matched_keywords = []
        score = 0.0

        for keyword, weight in rules.items():

            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, normalized):

                matched_keywords.append(keyword)
                score += weight

        if score > 0:

            candidates.append({
                "event_type": category,
                "matched_keywords": matched_keywords,
                "rule_score": score
            })

    candidates.sort(
        key=lambda item: item["rule_score"],
        reverse=True
    )

    if not candidates:

        return {
            "event_type": "OTHER",
            "matched_keywords": [],
            "rule_score": 0,
            "alternatives": [],
            "model_version": "v2"
        }

    return {
        **candidates[0],
        "alternatives": candidates[1:],
        "model_version": "v2"
    }
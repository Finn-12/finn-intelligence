import pytest

from src.event_classifier import (
    normalize_text,
    classify_event,
    classify_article
)


def test_normalize_text():
    assert normalize_text(
        "  NVIDIA Reports EARNINGS!!! "
    ) == "nvidia reports earnings"


@pytest.mark.parametrize(
    "headline, expected_category",
    [
        ("Anthropic announces IPO", "IPO"),
        ("RBC acquires fintech company", "M_AND_A"),
        ("NVIDIA reports record earnings", "EARNINGS"),
        ("Federal Reserve announces rate cut", "MONETARY_POLICY"),
        ("Bank suffers data breach", "CYBERSECURITY"),
        ("Government introduces AI regulation", "REGULATORY"),
        ("US announces new trade tariffs", "GEOPOLITICAL"),
        ("CEO announces resignation", "MANAGEMENT"),
        ("Company launches new AI model", "TECHNOLOGY"),
        ("Today is a beautiful day", "OTHER"),
    ]
)
def test_event_classification(headline, expected_category):

    result = classify_event(headline)

    assert result["event_type"] == expected_category


def test_empty_text():

    result = classify_event("")

    assert result["event_type"] == "OTHER"
    assert result["rule_score"] == 0


def test_multiple_categories():

    result = classify_event(
        "Company announces IPO and public listing "
        "as revenue increases"
    )

    assert result["event_type"] == "IPO"
    assert result["rule_score"] == 2


def test_preserve_article_metadata():

    article = {
        "title": "NVIDIA reports earnings",
        "source": "CNBC",
        "url": "https://example.com/article"
    }

    result = classify_article(article)

    assert result["source"] == "CNBC"
    assert result["url"] == article["url"]
    assert result["event_type"] == "EARNINGS"
    assert "event_type" not in article


def test_keyword_boundary():

    result = classify_event("The tripod is expensive")

    assert result["event_type"] == "OTHER"
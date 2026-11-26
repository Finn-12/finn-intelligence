import pytest

from src.event_classifier_v2 import classify_event_v2


@pytest.mark.parametrize(
    "headline, expected",
    [
        ("Anthropic announces IPO", "IPO"),
        ("RBC acquires fintech company", "M_AND_A"),
        ("NVIDIA reports earnings", "EARNINGS"),
        ("Federal Reserve announces rate cut", "MONETARY_POLICY"),
        ("Hackers steal customer information", "CYBERSECURITY"),
        ("Retailer misses analyst expectations", "EARNINGS"),
        ("US announces new tariffs", "GEOPOLITICAL"),
        ("Today is a beautiful day", "OTHER")
    ]
)
def test_classification_regression(headline, expected):

    result = classify_event_v2(headline)

    assert result["event_type"] == expected


def test_weighted_classification():

    result = classify_event_v2(
        "Anthropic announces IPO as revenue and profit increase"
    )

    assert result["event_type"] == "IPO"


def test_alternative_categories():

    result = classify_event_v2(
        "Anthropic announces IPO as revenue increases"
    )

    assert len(result["alternatives"]) > 0

    assert result["alternatives"][0]["event_type"] == "EARNINGS"


def test_model_version():

    result = classify_event_v2("Company announces IPO")

    assert result["model_version"] == "v2"
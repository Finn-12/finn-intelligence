import pytest

from src.config import get_model_version

from src.model_registry import (
    get_classifier,
    classify_article
)


def test_default_model(monkeypatch):

    monkeypatch.delenv(
        "FINN_MODEL_VERSION",
        raising=False
    )

    assert get_model_version() == "v2"


def test_select_v1(monkeypatch):

    monkeypatch.setenv(
        "FINN_MODEL_VERSION",
        "v1"
    )

    assert get_model_version() == "v1"


def test_invalid_configuration(monkeypatch):

    monkeypatch.setenv(
        "FINN_MODEL_VERSION",
        "v99"
    )

    with pytest.raises(ValueError):
        get_model_version()


def test_invalid_model():

    with pytest.raises(ValueError):
        get_classifier("v99")


def test_model_switching():

    article = {
        "title": (
            "Anthropic announces IPO "
            "as revenue and profit increase"
        )
    }

    v1 = classify_article(article, "v1")
    v2 = classify_article(article, "v2")

    assert v1["event_type"] == "EARNINGS"
    assert v2["event_type"] == "IPO"


def test_model_version_metadata():

    article = {
        "title": "Company announces IPO"
    }

    result = classify_article(article, "v2")

    assert result["model_version"] == "v2"
    assert result["event_type"] == "IPO"


def test_environment_model_selection(monkeypatch):

    monkeypatch.setenv(
        "FINN_MODEL_VERSION",
        "v1"
    )

    result = classify_article({
        "title": "Company announces IPO"
    })

    assert result["model_version"] == "v1"
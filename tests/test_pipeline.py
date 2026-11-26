import json
import pytest

from src import pipeline


@pytest.fixture
def sample_articles():

    return [
        {
            "title": "Anthropic announces IPO",
            "source": "CNBC",
            "summary": "",
            "url": "https://example.com/1"
        },
        {
            "title": "NVIDIA reports earnings",
            "source": "CNBC",
            "summary": "",
            "url": "https://example.com/2"
        },
        {
            "title": "Today is a beautiful day",
            "source": "CNBC",
            "summary": "",
            "url": "https://example.com/3"
        }
    ]
def test_classify_articles(sample_articles):

    results = pipeline.classify_articles(
        sample_articles
    )

    assert len(results) == 3

    assert results[0]["event_type"] == "IPO"
    assert results[1]["event_type"] == "EARNINGS"
    assert results[2]["event_type"] == "OTHER"


def test_empty_batch():

    assert pipeline.classify_articles([]) == []


def test_original_data_preserved(sample_articles):

    results = pipeline.classify_articles(
        sample_articles
    )

    assert results[0]["source"] == "CNBC"

    assert results[0]["url"] == (
        sample_articles[0]["url"]
    )

    assert "event_type" not in sample_articles[0]

def test_generate_statistics(sample_articles):

    classified = pipeline.classify_articles(
        sample_articles
    )

    stats = pipeline.generate_statistics(
        classified
    )

    assert stats["total_articles"] == 3
    assert stats["classified_articles"] == 2
    assert stats["unclassified_articles"] == 1
    assert stats["classification_rate"] == 66.67

    assert stats["event_distribution"] == {
        "IPO": 1,
        "EARNINGS": 1,
        "OTHER": 1
    }


def test_empty_statistics():

    stats = pipeline.generate_statistics([])

    assert stats["total_articles"] == 0
    assert stats["classification_rate"] == 0
    assert stats["event_distribution"] == {}

def test_save_classified_articles(
    sample_articles,
    tmp_path,
    monkeypatch
):

    output = tmp_path / "classified_news.json"

    monkeypatch.setattr(
        pipeline,
        "OUTPUT_PATH",
        output
    )

    classified = pipeline.classify_articles(
        sample_articles
    )

    pipeline.save_classified_articles(classified)

    assert output.exists()

    with output.open("r", encoding="utf-8") as file:
        saved = json.load(file)

    assert saved == classified

def test_run_pipeline(
    sample_articles,
    tmp_path,
    monkeypatch
):

    output = tmp_path / "classified_news.json"

    monkeypatch.setattr(
        pipeline,
        "load_articles",
        lambda: sample_articles
    )

    monkeypatch.setattr(
        pipeline,
        "OUTPUT_PATH",
        output
    )

    stats = pipeline.run_pipeline()

    assert stats["total_articles"] == 3
    assert stats["classified_articles"] == 2

    assert output.exists()

    with output.open("r", encoding="utf-8") as file:
        saved = json.load(file)

    assert len(saved) == 3
    assert saved[0]["event_type"] == "IPO"
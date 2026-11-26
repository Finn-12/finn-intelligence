from src.news_collector import deduplicate_articles
import pytest
import feedparser

from unittest.mock import patch
from src.news_collector import fetch_news

def test_remove_duplicate_articles():
    articles = [
        {"title": "NVIDIA earnings", "url": "https://example.com/1"},
        {"title": "Apple earnings", "url": "https://example.com/2"},
        {"title": "NVIDIA earnings", "url": "https://example.com/1"},
    ]

    result = deduplicate_articles(articles)

    assert len(result) == 2


def test_empty_articles():
    result = deduplicate_articles([])

    assert result == []


def test_missing_url():
    articles = [
        {"title": "Article without URL"}
    ]

    result = deduplicate_articles(articles)

    assert result == []


def test_all_unique_articles():
    articles = [
        {"title": "NVIDIA", "url": "https://example.com/1"},
        {"title": "Apple", "url": "https://example.com/2"},
    ]

    result = deduplicate_articles(articles)

    assert result == articles


def test_preserve_first_occurrence():
    articles = [
        {"title": "Original headline", "url": "https://example.com/1"},
        {"title": "Updated headline", "url": "https://example.com/1"},
    ]

    result = deduplicate_articles(articles)

    assert result == [articles[0]]

@patch("src.news_collector.feedparser.parse")
def test_fetch_news_success(mock_parse):

    mock_parse.return_value = feedparser.FeedParserDict(
        status=200,
        bozo=False,
        entries=[
            {
                "title": "NVIDIA announces earnings",
                "link": "https://example.com/nvidia",
                "published": "Wed, 25 Nov 2026 12:00:00 GMT",
                "summary": "NVIDIA reports earnings."
            }
        ]
    )

    result = fetch_news()

    assert len(result) == 1
    assert result[0]["source"] == "CNBC"
    assert result[0]["title"] == "NVIDIA announces earnings"
    mock_parse.assert_called_once()

@patch("src.news_collector.feedparser.parse")
def test_fetch_news_network_failure(mock_parse):
    mock_parse.side_effect = ConnectionError(
        "Network unavailable"
    )

    with pytest.raises(ConnectionError):
        fetch_news()


@patch("src.news_collector.feedparser.parse")
def test_fetch_news_server_error(mock_parse):
    mock_parse.return_value = feedparser.FeedParserDict(
        status=503,
        bozo=False,
        entries=[]
    )

    with pytest.raises(RuntimeError, match="HTTP error"):
        fetch_news()

from src import news_collector


def test_json_storage(tmp_path, monkeypatch):

    test_file = tmp_path / "news.json"

    monkeypatch.setattr(
        news_collector,
        "DATA_PATH",
        test_file
    )

    articles = [
        {
            "title": "NVIDIA earnings",
            "url": "https://example.com/nvidia"
        }
    ]

    news_collector.save_articles(articles)

    assert test_file.exists()
    assert news_collector.load_articles() == articles
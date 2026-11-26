from src.config import get_model_version

from src.event_classifier import classify_event
from src.event_classifier_v2 import classify_event_v2


MODEL_REGISTRY = {
    "v1": classify_event,
    "v2": classify_event_v2
}


def get_classifier(version=None):

    if version is None:
        version = get_model_version()

    if version not in MODEL_REGISTRY:
        raise ValueError(
            f"Unknown model: {version}"
        )

    return MODEL_REGISTRY[version]


def classify_article(article: dict, version=None):

    if version is None:
        version = get_model_version()

    classifier = get_classifier(version)

    title = article.get("title") or ""
    summary = article.get("summary") or ""

    result = classifier(f"{title} {summary}")

    return {
        **article,
        **result,
        "model_version": version
    }
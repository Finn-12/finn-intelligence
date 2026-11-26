import os

SUPPORTED_MODELS = ("v1", "v2")


def get_model_version() -> str:

    version = os.getenv(
        "FINN_MODEL_VERSION",
        "v2"
    ).strip().lower()

    if version not in SUPPORTED_MODELS:
        raise ValueError(
            f"Unsupported model version: {version}"
        )

    return version
# FINN Intelligence
## Financial Event Classification

FINN Intelligence supports two configurable
financial event classification models.

### Run the pipeline

    python -m src.pipeline

### Select a model

    FINN_MODEL_VERSION=v1 python -m src.pipeline
    FINN_MODEL_VERSION=v2 python -m src.pipeline

### Evaluate model performance

    python -m evaluation.compare_models

### Run automated tests

    python -m pytest --cov=src

### Benchmark results

| Model | Accuracy | Macro F1 |
|-------|----------|----------|
| V1    | 75%      | 77.78%   |
| V2    | 85%      | 85.71%   |

See docs/model_card.md for evaluation
methodology and model limitations.
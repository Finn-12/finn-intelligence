import time
import json

from pathlib import Path

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

from evaluation.benchmark import BENCHMARK
from src.event_classifier import classify_event
from src.event_classifier_v2 import classify_event_v2


def evaluate_model(model_name, classifier):

    y_true = []
    y_pred = []

    start = time.perf_counter()

    for headline, expected in BENCHMARK:

        result = classifier(headline)

        y_true.append(expected)
        y_pred.append(result["event_type"])

    elapsed = time.perf_counter() - start

    return {
        "model": model_name,
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(
            y_true, y_pred,
            average="macro",
            zero_division=0
        ),
        "recall": recall_score(
            y_true, y_pred,
            average="macro",
            zero_division=0
        ),
        "f1_score": f1_score(
            y_true, y_pred,
            average="macro",
            zero_division=0
        ),
        "execution_time_ms": elapsed * 1000,
        "sample_size": len(BENCHMARK)
    }


def compare_models():

    results = [
        evaluate_model("V1 - Baseline", classify_event),
        evaluate_model("V2 - Weighted", classify_event_v2)
    ]

    print("\nFINN INTELLIGENCE - MODEL COMPARISON")
    print("=" * 50)

    for result in results:
        print(json.dumps(result, indent=4))

    improvement = (
        results[1]["accuracy"] -
        results[0]["accuracy"]
    ) * 100

    print(
        f"\nAccuracy improvement: "
        f"{improvement:+.2f} percentage points"
    )

    output = Path("evaluation/results")
    output.mkdir(parents=True, exist_ok=True)

    with (output / "model_comparison.json").open("w") as file:
        json.dump(results, file, indent=4)

    return results

def plot_comparison(results):

    import matplotlib.pyplot as plt

    metrics = [
        "accuracy",
        "precision",
        "recall",
        "f1_score"
    ]

    x = list(range(len(metrics)))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.bar(
        [i - width / 2 for i in x],
        [results[0][m] for m in metrics],
        width,
        label="V1 - Baseline"
    )

    ax.bar(
        [i + width / 2 for i in x],
        [results[1][m] for m in metrics],
        width,
        label="V2 - Weighted"
    )

    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Score")
    ax.set_title("FINN Intelligence - Model Performance")
    ax.legend()

    plt.tight_layout()

    plt.savefig(
        "evaluation/results/model_comparison.png",
        dpi=150
    )

    plt.close()

if __name__ == "__main__":
    results = compare_models()
    plot_comparison(results)
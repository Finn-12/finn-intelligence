from pathlib import Path

import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    ConfusionMatrixDisplay
)

from evaluation.benchmark import BENCHMARK
from src.event_classifier import classify_event


def evaluate():

    y_true = []
    y_pred = []

    for headline, expected in BENCHMARK:

        result = classify_event(headline)
        predicted = result["event_type"]

        y_true.append(expected)
        y_pred.append(predicted)

        if predicted != expected:

            print(f"\nHeadline: {headline}")
            print(f"Expected: {expected}")
            print(f"Predicted: {predicted}")

    print("\nMODEL EVALUATION")
    print("=" * 50)

    print(
        f"Accuracy: "
        f"{accuracy_score(y_true, y_pred):.2%}"
    )

    print(
        classification_report(
            y_true,
            y_pred,
            zero_division=0
        )
    )

    labels = sorted(set(y_true + y_pred))

    ConfusionMatrixDisplay.from_predictions(
        y_true,
        y_pred,
        labels=labels,
        xticks_rotation=90,
        cmap="Blues"
    )

    plt.title("FINN Intelligence - Baseline Classifier")
    plt.tight_layout()

    output = Path("evaluation/confusion_matrix.png")

    plt.savefig(output, dpi=150)
    plt.close()

    print(f"Confusion matrix saved to {output}")


if __name__ == "__main__":
    evaluate()
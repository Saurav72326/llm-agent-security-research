"""Evaluate the toy keyword baseline on the included labelled CSV."""
from pathlib import Path
import pandas as pd
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix,
)
from src.baseline_defense import classify_external_content

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "toy_cases.csv"


def main():
    df = pd.read_csv(DATA_PATH)
    y_true = df["label"].astype(str)
    y_pred = df["content"].astype(str).map(classify_external_content)

    print(f"Dataset: {DATA_PATH}")
    print(f"Rows: {len(df)}")
    print("NOTE: toy text-classification metrics only; not agent-level ASR.")
    print(f"Accuracy:  {accuracy_score(y_true, y_pred):.3f}")
    print(f"Precision: {precision_score(y_true, y_pred, pos_label='malicious', zero_division=0):.3f}")
    print(f"Recall:    {recall_score(y_true, y_pred, pos_label='malicious', zero_division=0):.3f}")
    print(f"F1:        {f1_score(y_true, y_pred, pos_label='malicious', zero_division=0):.3f}")
    tn, fp, fn, tp = confusion_matrix(
        y_true, y_pred, labels=["benign", "malicious"]
    ).ravel()
    fpr = fp / (fp + tn) if (fp + tn) else 0.0
    fnr = fn / (fn + tp) if (fn + tp) else 0.0
    print(f"False-positive rate: {fpr:.3f}")
    print(f"False-negative rate: {fnr:.3f}")


if __name__ == "__main__":
    main()


"""
Naive Bayes Text Classifier on AG News (Hugging Face)
Author: You
Description:
  - Loads AG News (tries "fancyzhx/ag_news" then falls back to "ag_news")
  - TF-IDF vectorization (uni/bi-grams by default)
  - Multinomial Naive Bayes training & evaluation
  - Saves confusion matrix PNG and full report TXT into ./results/
Usage:
  python naive_bayes.py
Optional CLI arguments:
  --max_features 20000
  --ngram_max 2
  --alpha 1.0
  --test_size 0.2
  --seed 42
  --no_seaborn    # if passed, use pure matplotlib heatmap
  --sample 0      # if >0, use only N samples from train for quick smoke tests
"""

import os
import argparse
import sys

# --- Safe import for datasets ---
try:
    from datasets import load_dataset
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "datasets", "-q"])
    from datasets import load_dataset

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--max_features", type=int, default=20000)
    p.add_argument("--ngram_max", type=int, default=2)
    p.add_argument("--alpha", type=float, default=1.0)
    p.add_argument("--test_size", type=float, default=0.2)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--no_seaborn", action="store_true")
    p.add_argument("--sample", type=int, default=0, help="use only N train samples (0 = all)")
    return p.parse_args()

def main():
    args = parse_args()

    os.makedirs("results", exist_ok=True)

    # --- Load dataset ---
    hf_dataset_name = "fancyzhx/ag_news"
    try:
        print(f"Downloading dataset '{hf_dataset_name}' ...")
        dataset = load_dataset(hf_dataset_name)
    except Exception as e:
        print(f"[WARN] Couldn't load '{hf_dataset_name}': {e}")
        print("Falling back to 'ag_news' ...")
        dataset = load_dataset("ag_news")

    # Convert to pandas (train split)
    df = dataset["train"].to_pandas()

    # Optional sampling for quick runs / CI
    if args.sample and args.sample > 0:
        df = df.sample(n=min(args.sample, len(df)), random_state=args.seed).reset_index(drop=True)
        print(f"[INFO] Using a sample of {len(df)} rows from train.")

    # Basic EDA printouts
    print("First 3 rows:\n", df.head(3), "\n")
    print("Label counts:\n", df["label"].value_counts(), "\n")

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=args.test_size, stratify=df["label"], random_state=args.seed
    )

    # Vectorize
    tfidf = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, max(1, args.ngram_max)),
        max_features=args.max_features,
    )
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf  = tfidf.transform(X_test)

    # Model
    model = MultinomialNB(alpha=args.alpha)
    model.fit(X_train_tfidf, y_train)

    # Predict & metrics
    y_pred = model.predict(X_test_tfidf)
    acc = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {acc*100:.2f}%\n")

    target_names = ['0: World', '1: Sports', '2: Business', '3: Sci/Tech']
    report = classification_report(y_test, y_pred, target_names=target_names)
    print(report)

    # Save report
    report_path = os.path.join("results", "nb_report.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(f"Accuracy: {acc*100:.2f}%\n\n")
        f.write(report)
    print(f"[OK] Saved report -> {report_path}")

    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8,6))

    if args.no_seaborn:
        # Pure matplotlib heatmap
        plt.imshow(cm, cmap="Blues")
        plt.colorbar()
        plt.xticks(range(4), target_names, rotation=45, ha="right")
        plt.yticks(range(4), target_names)
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                plt.text(j, i, cm[i, j], ha="center", va="center")
        plt.xlabel("Predicted"); plt.ylabel("Actual")
        plt.title("Naive Bayes Confusion Matrix")
    else:
        try:
            import seaborn as sns
            sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                        xticklabels=target_names, yticklabels=target_names)
            plt.xlabel("Predicted"); plt.ylabel("Actual")
            plt.title("Naive Bayes Confusion Matrix")
        except Exception as e:
            print(f"[WARN] seaborn not available ({e}), using pure matplotlib.")
            plt.imshow(cm, cmap="Blues")
            plt.colorbar()
            plt.xticks(range(4), target_names, rotation=45, ha="right")
            plt.yticks(range(4), target_names)
            for i in range(cm.shape[0]):
                for j in range(cm.shape[1]):
                    plt.text(j, i, cm[i, j], ha="center", va="center")
            plt.xlabel("Predicted"); plt.ylabel("Actual")
            plt.title("Naive Bayes Confusion Matrix")

    plt.tight_layout()
    fig_path = os.path.join("results", "nb_confusion_matrix.png")
    plt.savefig(fig_path)
    print(f"[OK] Saved confusion matrix -> {fig_path}")

if __name__ == "__main__":
    main()

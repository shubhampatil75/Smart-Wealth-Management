"""
Smart Wealth Management — Module 2: Financial Sentiment NLP Model
Trains and evaluates multiple NLP classification models on the Financial PhraseBank dataset.
Adheres to ML Best Practices:
- Strict train-test separation before feature extraction
- Stratified sampling with class-imbalance handling
- Baseline vs. Multi-Model comparison (Dummy, MNB, CNB, Logistic Regression, Linear SVC)
- 5-Fold Cross-Validation, Confusion Matrices, Precision/Recall/F1 metrics
- Exports production pipeline to models/sentiment_pipeline.joblib
"""

from pathlib import Path
import json
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.dummy import DummyClassifier
from sklearn.naive_bayes import MultinomialNB, ComplementNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score

# Paths setup
DATA_PATH = Path("data/financial_news/financial_phrasebank.csv")
MODELS_DIR = Path("models")
OUTPUT_DIR = Path("data/processed/sentiment")

MODELS_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LABEL_MAP = {
    0: "Negative",
    1: "Neutral",
    2: "Positive"
}

def load_data():
    df = pd.read_csv(DATA_PATH)
    print(f"[1] Dataset Loaded: {len(df):,} sentences.")
    print("    Class distribution:")
    for label_id, name in LABEL_MAP.items():
        count = (df["label"] == label_id).sum()
        pct = (count / len(df)) * 100
        print(f"      - {name} ({label_id}): {count:,} ({pct:.1f}%)")
    return df

def train_and_evaluate():
    df = load_data()
    X = df["sentence"]
    y = df["label"]
    
    # 1. Stratified Train / Test Split (Strict Ordering)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )
    print(f"\n[2] Data Split: Train={len(X_train):,}, Test={len(X_test):,}")
    
    # 2. Define Model Candidates with TF-IDF Vectorizer
    # TF-IDF parameters: unigrams + bigrams, sublinear tf scaling
    tfidf_params = {
        "ngram_range": (1, 2),
        "min_df": 2,
        "max_df": 0.90,
        "sublinear_tf": True
    }
    
    candidates = {
        "Majority Baseline": DummyClassifier(strategy="most_frequent"),
        "Multinomial Naive Bayes": MultinomialNB(alpha=0.5),
        "Complement Naive Bayes": ComplementNB(alpha=0.5),
        "Logistic Regression (Balanced)": LogisticRegression(
            C=3.0,
            class_weight="balanced",
            max_iter=1000,
            random_state=42
        ),
        "Linear SVC (Balanced)": LinearSVC(
            C=1.0,
            class_weight="balanced",
            random_state=42
        )
    }
    
    results = []
    trained_pipelines = {}
    
    print("\n[3] Model Training & 5-Fold Stratified Cross-Validation...")
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    
    for name, clf in candidates.items():
        pipe = Pipeline([
            ("tfidf", TfidfVectorizer(**tfidf_params)),
            ("clf", clf)
        ])
        
        # Cross-validation on training data only
        cv_scores = cross_val_score(pipe, X_train, y_train, cv=skf, scoring="f1_macro")
        
        # Fit on entire training data
        pipe.fit(X_train, y_train)
        trained_pipelines[name] = pipe
        
        # Predict on held-out test set
        y_pred = pipe.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        f1_macro = f1_score(y_test, y_pred, average="macro")
        f1_weighted = f1_score(y_test, y_pred, average="weighted")
        
        results.append({
            "Model": name,
            "CV_F1_Macro_Mean": round(float(cv_scores.mean()), 4),
            "CV_F1_Macro_Std": round(float(cv_scores.std()), 4),
            "Test_Accuracy": round(float(acc), 4),
            "Test_F1_Macro": round(float(f1_macro), 4),
            "Test_F1_Weighted": round(float(f1_weighted), 4),
        })
        
    results_df = pd.DataFrame(results).sort_values(by="Test_F1_Macro", ascending=False).reset_index(drop=True)
    
    print("\n" + "=" * 75)
    print(" MODEL COMPARISON LEADERBOARD")
    print("=" * 75)
    print(results_df.to_string(index=False))
    
    # 4. Select Best Model
    best_model_name = results_df.iloc[0]["Model"]
    best_pipeline = trained_pipelines[best_model_name]
    print(f"\n[4] Best Performing Model: {best_model_name}")
    
    # Detailed Evaluation on Best Model
    y_test_pred = best_pipeline.predict(X_test)
    target_names = [LABEL_MAP[i] for i in sorted(LABEL_MAP.keys())]
    
    print("\n--- Classification Report (Held-out Test Set) ---")
    print(classification_report(y_test, y_test_pred, target_names=target_names))
    
    cm = confusion_matrix(y_test, y_test_pred)
    cm_df = pd.DataFrame(cm, index=[f"True_{name}" for name in target_names], columns=[f"Pred_{name}" for name in target_names])
    print("--- Confusion Matrix ---")
    print(cm_df)
    
    # 5. Export Best Model and Metrics
    model_export_path = MODELS_DIR / "sentiment_pipeline.joblib"
    joblib.dump(best_pipeline, model_export_path)
    print(f"\n[5] Saved production model pipeline to: {model_export_path.resolve()}")
    
    # Export metrics summary
    metrics_export = {
        "best_model": best_model_name,
        "test_accuracy": float(results_df.iloc[0]["Test_Accuracy"]),
        "test_f1_macro": float(results_df.iloc[0]["Test_F1_Macro"]),
        "test_f1_weighted": float(results_df.iloc[0]["Test_F1_Weighted"]),
        "class_mapping": LABEL_MAP,
        "leaderboard": results_df.to_dict(orient="records"),
        "confusion_matrix": cm.tolist()
    }
    
    with open(OUTPUT_DIR / "sentiment_evaluation.json", "w") as f:
        json.dump(metrics_export, f, indent=4)
        
    results_df.to_csv(OUTPUT_DIR / "model_leaderboard.csv", index=False)
    cm_df.to_csv(OUTPUT_DIR / "best_model_confusion_matrix.csv")
    
    # 6. Live Inference Demonstration on Indian Market News
    print("\n--- Live Inference Demonstration (Indian Stock Market Headlines) ---")
    demo_headlines = [
        "Reliance Industries reports a 15% jump in net profit driven by strong oil-to-chemicals and retail growth.",
        "TCS bags mega multi-million dollar cloud transformation deal from European banking giant.",
        "HDFC Bank shares drop 3% following margin compression and rising cost of funds in Q3.",
        "Infosys maintains FY26 revenue guidance between 3.75% and 4.5% in constant currency terms.",
        "Nifty 50 touches fresh record high as foreign institutional investors turn net buyers."
    ]
    
    preds = best_pipeline.predict(demo_headlines)
    for headline, pred in zip(demo_headlines, preds):
        sentiment = LABEL_MAP[pred]
        tag = "[+]" if sentiment == "Positive" else ("[-]" if sentiment == "Negative" else "[~]")
        print(f" {tag} [{sentiment.upper():<8}] {headline}")
        
    print(f"\n[OK] Module 2 successfully executed. Artifacts saved in {OUTPUT_DIR.resolve()} and {MODELS_DIR.resolve()}")

if __name__ == "__main__":
    train_and_evaluate()

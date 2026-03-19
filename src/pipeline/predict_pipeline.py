import os
import sys
import joblib
import numpy as np
import pandas as pd

# Add src to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from preprocessing.pdf_extractor import extract_text_from_pdf
from feature_engineering.extract_features import extract_features

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))

model = joblib.load(os.path.join(PROJECT_ROOT, "models/best_model.pkl"))
scaler = joblib.load(os.path.join(PROJECT_ROOT, "models/scaler.pkl"))

def predict_from_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    text = extract_text_from_pdf(pdf_path)
    features = extract_features(text)

    # IMPORTANT: same order as training
    feature_values = [
        features["word_count"],
        features["references"],
        features["readability"],
        features["novelty"],
        features["avg_word_length"]
    
    ]

    # Use DataFrame (fix warning + consistency)
    X = pd.DataFrame([feature_values], columns=[
        "word_count",
        "references",
        "readability",
        "novelty",
        "avg_word_length"
    ])

    X = scaler.transform(X)

    prediction = model.predict(X)[0]
    proba = model.predict_proba(X)[0]
    confidence = max(proba)

    result = "Publishable ✅" if prediction == 1 else "Not Publishable ❌"

    reasons = []
    if prediction == 0:
        if features["readability"] >= 25:
            reasons.append("The language used appears too simplistic or informal. Publishable papers typically use more complex, formal academic terminology.")
        if features["word_count"] < 2500:
            reasons.append("The word count is quite low, suggesting a lack of depth or insufficient detail in methodology/results.")
        if features["novelty"] < 0.35:
            reasons.append("The paper has a low novelty score, lacking typical keywords (e.g., 'proposed', 'novel', 'method') that indicate new contributions.")
        if features["avg_word_length"] < 5.5:
            reasons.append("The average word length is relatively low, which may indicate a lack of specialized academic vocabulary.")
        
        # Fallback reason if none of the explicit rules hit
        if not reasons:
            reasons.append("The model identified patterns inconsistent with typical publishable research material based on overall feature distribution.")

    return result, features, confidence, reasons

if __name__ == "__main__":
    pdf_path = os.path.join(PROJECT_ROOT, "data/Publishable")

    pdf_files = [f for f in os.listdir(pdf_path) if f.endswith('.pdf')]

    if pdf_files:
        pdf_path = os.path.join(pdf_path, pdf_files[0])

        result, features, confidence, reasons = predict_from_pdf(pdf_path)

        print("\n📊 Features:", features)
        print("📌 Prediction:", result)
        print(f"🎯 Confidence: {confidence:.2f}")
        if reasons:
            print("📝 Reasons:", reasons)
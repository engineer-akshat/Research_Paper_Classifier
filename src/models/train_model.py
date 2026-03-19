import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

DATA_PATH = "data/processed/processed_dataset.csv"

def train_model():
    df = pd.read_csv(DATA_PATH)

    print("Dataset shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nClass Distribution:\n", df['label'].value_counts())

    # Features & target
    X = df.drop(columns=['label'])
    y = df['label']

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Scaling
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # MODELS (balanced added)
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, class_weight='balanced'),
        "Random Forest": RandomForestClassifier(n_estimators=100, class_weight='balanced')
    }

    best_model = None
    best_score = 0
    best_name = ""

    for name, model in models.items():
        print(f"\n🔹 Training {name}...")

        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        print("Accuracy:", accuracy_score(y_test, y_pred))
        print("Report:\n", classification_report(y_test, y_pred))

        # Cross-validation
        cv_scores = cross_val_score(model, X, y, cv=5)
        mean_score = cv_scores.mean()

        print("CV Scores:", cv_scores)
        print("Mean CV Accuracy:", mean_score)

        if mean_score > best_score:
            best_score = mean_score
            best_model = model
            best_name = name

    # Save model + scaler
    os.makedirs("models", exist_ok=True)

    joblib.dump(best_model, "models/best_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")

    print(f"\n✅ Best Model: {best_name}")
    print("✅ Model + Scaler saved")


if __name__ == "__main__":
    train_model()
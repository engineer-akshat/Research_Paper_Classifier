import pandas as pd
import os

INPUT_PATH = "data/raw/dataset.csv"
OUTPUT_PATH = "data/processed/processed_dataset.csv"

def process_dataset():
    df = pd.read_csv(INPUT_PATH)

    print("Original dataset size:", df.shape)

    # Rename target column
    df = df.rename(columns={'publishable': 'label'})

    # Drop unnecessary columns
    df = df.drop(columns=['paper_id'], errors='ignore')

    # Handle missing values
    df = df.fillna(0)

    # Save processed dataset
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("✅ Processed dataset saved at:", OUTPUT_PATH)
    print("Final shape:", df.shape)

if __name__ == "__main__":
    process_dataset()
import os
import sys
import pandas as pd

# Add src directory to path to allow imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pdf_extractor import extract_text_from_pdf
from feature_engineering.extract_features import extract_features

data = []

publishable_folder = "/Users/akshatsoni/Desktop/Research-Paper-Classifier/data/Publishable"
non_publishable_folder = "/Users/akshatsoni/Desktop/Research-Paper-Classifier/data/Non-Publishable"


# -----------------------------
# Process Publishable Papers
# -----------------------------
for file in os.listdir(publishable_folder):

    if not file.endswith(".pdf"):
        continue

    try:
        path = os.path.join(publishable_folder, file)
        text = extract_text_from_pdf(path)
        
        feats = extract_features(text)
        feats["paper_id"] = file
        feats["publishable"] = 1
        data.append(feats)

    except Exception as e:
        print(f"Error processing {file}: {e}")


# -----------------------------
# Process Non Publishable Papers
# -----------------------------
for file in os.listdir(non_publishable_folder):

    if not file.endswith(".pdf"):
        continue

    try:
        path = os.path.join(non_publishable_folder, file)
        text = extract_text_from_pdf(path)
        
        feats = extract_features(text)
        feats["paper_id"] = file
        feats["publishable"] = 0
        data.append(feats)

    except Exception as e:
        print(f"Error processing {file}: {e}")


# -----------------------------
# Save Dataset
# -----------------------------
if data:
    df = pd.DataFrame(data)

    output_path = "/Users/akshatsoni/Desktop/Research-Paper-Classifier/data/raw/dataset.csv"

    df.to_csv(output_path, index=False)

    print(f"Dataset created successfully with {len(df)} records")
    print(f"Saved at: {output_path}")

else:
    print("No data was processed")
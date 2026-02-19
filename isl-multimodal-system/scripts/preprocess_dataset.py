import pandas as pd
from sklearn.model_selection import train_test_split
import os

def preprocess():
    df = pd.read_csv("data/raw/text2gloss_dataset.csv")

    train, val = train_test_split(df, test_size=0.2, random_state=42)

    os.makedirs("data/processed", exist_ok=True)

    train.to_csv("data/processed/train.csv", index=False)
    val.to_csv("data/processed/val.csv", index=False)

    print("Dataset split completed.")

if __name__ == "__main__":
    preprocess()

from datasets import load_dataset
from pathlib import Path

output_dir = Path("data/financial_news")
output_dir.mkdir(parents=True, exist_ok=True)

dataset = load_dataset(
    "takala/financial_phrasebank",
    "sentences_allagree",
    trust_remote_code=True
)

df = dataset["train"].to_pandas()

output_file = output_dir / "financial_phrasebank.csv"
df.to_csv(output_file, index=False)

print("Rows:", len(df))
print("Columns:", df.columns.tolist())
print("Saved to:", output_file)
print("\nFirst 5 rows:")
print(df.head())

print("\nLabel distribution:")
print(df["label"].value_counts())

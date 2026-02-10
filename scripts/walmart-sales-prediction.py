# Run file as python scripts/walmart-sales-prediction.py
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.data.load_data import load_data
from src.utils.validate_data import validate_data
from src.data.preprocess_data import preprocess_data

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "Walmart.csv"
print(DATA_PATH)

def main():
   
   # ===== Load Data ===== #
   print("Loading data...")
   df = load_data(DATA_PATH)
   print("Data loaded successfully!")

   # ===== Validate Data ===== #
   ok, failed = validate_data(df)
   if not ok:
       raise ValueError(f"Data validation failed. Failed expectations: {failed}.")
   
   # ===== Preprocess Data ====== #
   print("\nPreprocessing data...")
   df = preprocess_data(df)

   PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "Walmart_processed.csv"
   PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)

   df.to_csv(PROCESSED_PATH, index=False)
   print(f"Processed dataset saved to {PROCESSED_PATH}. \n Dataset Shape: {df.shape}")

   

if __name__ == "__main__":
    main()



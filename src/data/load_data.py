from pathlib import Path
import pandas as pd

def load_data(file_path: str | Path) -> pd.DataFrame:
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path.resolve()}")
    
    return pd.read_csv(file_path)

    

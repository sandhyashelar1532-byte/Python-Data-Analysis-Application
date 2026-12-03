from pathlib import Path
import pandas as pd

def load_dataset(file_path):
    """Load a CSV or Excel dataset and validate its contents."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix in (".xlsx", ".xls"):
        df = pd.read_excel(path)
    else:
        raise ValueError("Supported formats are CSV, XLSX and XLS.")

    if df.empty:
        raise ValueError("The selected dataset is empty.")
    if len(df.columns) == 0:
        raise ValueError("The dataset has no columns.")
    return df

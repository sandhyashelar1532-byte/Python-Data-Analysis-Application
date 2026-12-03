import pandas as pd
import numpy as np

NUMERIC_COLUMNS = ["age", "math_score", "science_score", "english_score", "attendance"]

def clean_dataset(df):
    """Clean missing values, duplicate rows, and invalid numeric values."""
    original_rows = len(df)
    original_missing = int(df.isna().sum().sum())
    original_duplicates = int(df.duplicated().sum())

    cleaned = df.copy()
    cleaned.columns = [str(col).strip().lower().replace(" ", "_") for col in cleaned.columns]

    for column in NUMERIC_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    cleaned = cleaned.drop_duplicates()

    for column in NUMERIC_COLUMNS:
        if column in cleaned.columns:
            median_value = cleaned[column].median()
            if pd.notna(median_value):
                cleaned[column] = cleaned[column].fillna(median_value)

    if "student_name" in cleaned.columns:
        cleaned["student_name"] = cleaned["student_name"].fillna("Unknown").astype(str).str.strip()
    if "gender" in cleaned.columns:
        cleaned["gender"] = cleaned["gender"].fillna("Not specified").astype(str).str.strip().str.title()

    score_columns = [c for c in ["math_score", "science_score", "english_score"] if c in cleaned.columns]
    for column in score_columns:
        cleaned[column] = cleaned[column].clip(0, 100)

    if score_columns:
        cleaned["average_score"] = cleaned[score_columns].mean(axis=1).round(2)
        cleaned["performance"] = np.select(
            [cleaned["average_score"] >= 75, cleaned["average_score"] >= 50],
            ["Excellent", " متوسط"],
            default="Needs Improvement"
        )
        # Use clear English labels in the final dataset.
        cleaned.loc[cleaned["average_score"].between(50, 74.999), "performance"] = "Average"

    notes = {
        "original_rows": original_rows,
        "cleaned_rows": len(cleaned),
        "missing_values_found": original_missing,
        "duplicate_rows_removed": original_duplicates,
        "rows_removed": original_rows - len(cleaned)
    }
    return cleaned, notes

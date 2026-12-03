import pandas as pd

def generate_summary(df):
    """Create descriptive statistics and useful student performance insights."""
    score_columns = [c for c in ["math_score", "science_score", "english_score"] if c in df.columns]
    if not score_columns:
        raise ValueError("No score columns found. Expected math_score, science_score or english_score.")

    score_stats = {}
    for column in score_columns:
        score_stats[column] = {
            "mean": round(float(df[column].mean()), 2),
            "median": round(float(df[column].median()), 2),
            "minimum": round(float(df[column].min()), 2),
            "maximum": round(float(df[column].max()), 2)
        }

    summary = {
        "total_students": int(len(df)),
        "overall_average": round(float(df[score_columns].mean().mean()), 2),
        "subject_statistics": score_stats
    }

    if "performance" in df.columns:
        summary["performance_distribution"] = {
            str(key): int(value)
            for key, value in df["performance"].value_counts().items()
        }
    if "gender" in df.columns:
        summary["students_by_gender"] = {
            str(key): int(value) for key, value in df["gender"].value_counts().items()
        }
    if "attendance" in df.columns:
        summary["average_attendance"] = round(float(df["attendance"].mean()), 2)

    return summary

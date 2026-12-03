from pathlib import Path
from datetime import datetime

def generate_report(summary, cleaning_notes, api_result, output_dir):
    """Write a readable text report containing cleaning and analysis results."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "analysis_report.txt"

    lines = [
        "PYTHON DATA ANALYSIS & REPORTING APPLICATION",
        "=" * 52,
        f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
        "",
        "1. DATA CLEANING SUMMARY",
        "-" * 30,
        f"Rows before cleaning : {cleaning_notes['original_rows']}",
        f"Rows after cleaning  : {cleaning_notes['cleaned_rows']}",
        f"Missing values found : {cleaning_notes['missing_values_found']}",
        f"Duplicate rows removed: {cleaning_notes['duplicate_rows_removed']}",
        f"Rows removed         : {cleaning_notes['rows_removed']}",
        "",
        "2. DATA ANALYSIS",
        "-" * 30,
        f"Total students       : {summary['total_students']}",
        f"Overall average      : {summary['overall_average']}",
    ]

    if "average_attendance" in summary:
        lines.append(f"Average attendance  : {summary['average_attendance']}%")

    lines.extend(["", "Subject statistics:"])
    for subject, stats in summary["subject_statistics"].items():
        lines.extend([
            f"  {subject.replace('_score', '').title()}:",
            f"    Mean   : {stats['mean']}",
            f"    Median : {stats['median']}",
            f"    Min    : {stats['minimum']}",
            f"    Max    : {stats['maximum']}"
        ])

    if "performance_distribution" in summary:
        lines.extend(["", "Performance distribution:"])
        for category, count in summary["performance_distribution"].items():
            lines.append(f"  {category}: {count}")

    lines.extend([
        "",
        "3. REST API INTEGRATION",
        "-" * 30,
        f"Status  : {api_result['status']}",
        f"Records : {api_result['records']}",
        f"Details : {api_result['message']}",
        "",
        "Note: This is an educational analysis project, not an official academic assessment."
    ])

    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path

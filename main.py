from pathlib import Path
from data_loader import load_dataset
from data_cleaning import clean_dataset
from analysis import generate_summary
from visualization import create_visualizations
from api_handler import fetch_api_data
from report_generator import generate_report

BASE_DIR = Path(__file__).resolve().parent

def main():
    print("\n" + "=" * 58)
    print("       PYTHON DATA ANALYSIS & REPORTING APPLICATION")
    print("=" * 58)

    dataset_path = BASE_DIR / "dataset" / "student_data.csv"
    report_dir = BASE_DIR / "reports"
    chart_dir = BASE_DIR / "visualizations"
    api_dir = BASE_DIR / "api_data"

    try:
        raw_df = load_dataset(dataset_path)
        clean_df, cleaning_notes = clean_dataset(raw_df)
        clean_path = BASE_DIR / "dataset" / "cleaned_student_data.csv"
        clean_df.to_csv(clean_path, index=False)

        summary = generate_summary(clean_df)
        chart_paths = create_visualizations(clean_df, chart_dir)
        api_result = fetch_api_data(api_dir)
        report_path = generate_report(
            summary, cleaning_notes, api_result, report_dir
        )

        print("\nPROJECT COMPLETED SUCCESSFULLY!")
        print(f"Cleaned dataset : {clean_path}")
        print(f"Report          : {report_path}")
        print(f"Charts created  : {len(chart_paths)}")
        print(f"API status      : {api_result['status']}")
        print("\nOpen the reports and visualizations folders to view outputs.")

    except (FileNotFoundError, ValueError) as error:
        print(f"\nCould not complete analysis: {error}")
    except Exception as error:
        print(f"\nUnexpected error: {error}")
        print("Check that requirements are installed and try again.")

if __name__ == "__main__":
    main()

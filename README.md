# Python Data Analysis & Reporting Application

A beginner-friendly, end-to-end Python project that loads a student dataset, cleans and analyzes it, creates visualizations, consumes a REST API, and generates a text report.

## Features
- Load CSV and Excel datasets with Pandas
- Clean missing values, duplicate rows and invalid numeric values
- Use NumPy/Pandas for calculations and feature creation
- Calculate mean, median, minimum and maximum scores
- Create charts with Matplotlib and Seaborn
- Fetch JSON data from a public REST API using Requests
- Export cleaned data, API JSON/CSV and an automated report

## Project structure
```text
Python_Data_Analysis/
├── main.py
├── data_loader.py
├── data_cleaning.py
├── analysis.py
├── visualization.py
├── api_handler.py
├── report_generator.py
├── dataset/
│   └── student_data.csv
├── reports/
├── visualizations/
├── api_data/
├── requirements.txt
└── README.md
```

## Run on macOS
Open Terminal in this project folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
```

If `python3` is not available, install Python 3 from https://www.python.org/downloads/.

## Outputs
After running `main.py`, the application creates:
- `dataset/cleaned_student_data.csv`
- `reports/analysis_report.txt`
- `visualizations/subject_comparison.png`
- `visualizations/score_distribution.png`
- `visualizations/correlation_heatmap.png`
- `visualizations/performance_categories.png`
- `api_data/api_users.json` and `api_data/api_users.csv` (when the API is reachable)

## REST API used
The project uses JSONPlaceholder's public demo endpoint:
https://jsonplaceholder.typicode.com/users

Internet access is needed for this step. If the API is unreachable, the rest of the analysis continues and the report records the API status.

## Dataset
`dataset/student_data.csv` is a sample educational dataset created for this project. It intentionally contains a few missing values and a duplicate row so the cleaning process can be demonstrated. It is not real student or institutional data.

## Concepts demonstrated
Python modules and functions, exception handling, NumPy, Pandas DataFrames, data cleaning, descriptive statistics, data visualization, HTTP GET requests, JSON parsing and report generation.

## Limitations
This is an educational project. It does not predict student outcomes and should not be used for official academic decisions.

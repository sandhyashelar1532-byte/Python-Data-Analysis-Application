from pathlib import Path
import json
import requests
import pandas as pd

API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_api_data(output_dir, timeout=15):
    """Fetch sample REST API data and save the JSON and CSV responses."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    result = {"status": "Unavailable", "message": "", "records": 0}
    try:
        response = requests.get(API_URL, timeout=timeout)
        response.raise_for_status()
        payload = response.json()

        if not isinstance(payload, list):
            raise ValueError("Unexpected API response format.")

        with open(output_dir / "api_users.json", "w", encoding="utf-8") as file:
            json.dump(payload, file, indent=4, ensure_ascii=False)

        if payload:
            rows = []
            for user in payload:
                company = user.get("company") or {}
                address = user.get("address") or {}
                rows.append({
                    "id": user.get("id"),
                    "name": user.get("name"),
                    "username": user.get("username"),
                    "email": user.get("email"),
                    "city": address.get("city"),
                    "company": company.get("name")
                })
            pd.DataFrame(rows).to_csv(output_dir / "api_users.csv", index=False)

        result.update({
            "status": "Success",
            "message": f"Fetched data from {API_URL}",
            "records": len(payload)
        })
    except requests.RequestException as error:
        result["message"] = f"Network/API request failed: {error}"
    except (ValueError, json.JSONDecodeError) as error:
        result["message"] = f"Could not process API response: {error}"

    return result

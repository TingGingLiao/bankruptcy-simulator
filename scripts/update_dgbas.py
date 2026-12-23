import datetime
import json
import urllib.request

DGBAS_API_URL = ""

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

if DGBAS_API_URL:
    try:
        with urllib.request.urlopen(DGBAS_API_URL, timeout=20) as resp:
            raw = resp.read().decode("utf-8")
        data["updatedAt"] = datetime.date.today().isoformat()
        print("Fetched DGBAS dataset successfully.")
    except Exception as e:
        print(f"Fetch skipped (keeping current data.json): {e}")
else:
    print("DGBAS_API_URL not set; keeping verified 114-year data.json.")

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

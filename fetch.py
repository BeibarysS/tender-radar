import os, json
import requests
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("GOSZAKUP_TOKEN")
URL = "https://ows.goszakup.gov.kz/v3/lots"

def fetch_lots(limit=10):
    headers = {"Authorization": f"Bearer {TOKEN}"}
    resp = requests.get(URL, headers=headers, params={"limit": limit}, timeout=30)
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    data = fetch_lots()
    print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])
    with open("sample.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
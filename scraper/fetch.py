import requests

BASE_URL = "https://api.openbrewerydb.org/v1/breweries"

def fetch_page(page: int = 1, per_page: int = 50):
    params = {
        "page": page,
        "per_page": per_page
    }

    try:
        resp = requests.get(BASE_URL, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"[ERROR] Fetch failed on page {page}: {e}")
        return None

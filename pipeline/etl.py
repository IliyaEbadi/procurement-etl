from scraper.fetch import fetch_page
from scraper.parse import parse_items
from utils.cleaner import clean_item
from storage.database import save_item, init_db

def run_etl(pages=5):
    print(f"[INFO] Running ETL for {pages} pages...")

    init_db()

    for page in range(1, pages + 1):
        json_data = fetch_page(page)

        if not json_data:
            continue

        raw_items = parse_items(json_data)

        for r in raw_items:
            clean = clean_item(r)
            save_item(clean)

    print("[INFO] ETL complete.")

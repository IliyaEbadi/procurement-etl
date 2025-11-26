import pipeline.etl as etl
from storage.database import count_items

if __name__ == "__main__":
    etl.run_etl(pages=5)
    print(f"[INFO] Total records stored: {count_items()}")

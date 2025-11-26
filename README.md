# Procurement ETL Pipeline

## Overview
A small Python ETL pipeline that:
- Fetches data from a public API  
- Cleans and validates each record  
- Stores everything in a local SQLite database  
- Uses a simple folder structure for easy extension  

## Features
- Paginated API requests  
- Basic data cleaning  
- Automatic database creation  
- Modular code structure  
- Lightweight and easy to run  

## Tech Stack
- Python 3  
- Requests  
- SQLite (built-in)  

## Project Structure
- `run.py` — main entry point for the ETL  
- `scraper/` — handles API fetching  
- `pipeline/` — ETL logic  
- `storage/` — SQLite interaction  
- `utils/` — small helpers (cleaning, formatting)

## How to Run
1. Create a virtual environment  
2. Install dependencies with `pip install -r requirements.txt`  
3. Run the pipeline:

```bash
python run.py

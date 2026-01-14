
# Price ML Service

FastAPI-based machine learning service for price forecasting.

## Features
- Time-series forecasting using Prophet
- Predicts future prices from historical data
- Used by PriceScraper frontend for AI Buy/Wait recommendation

## Tech Stack
- Python
- FastAPI
- Prophet
- Pandas

## Setup

```bash
python -m venv .venv
pip install -r requirements.txt

## run 
python -m uvicorn main:app --reload --port 8000
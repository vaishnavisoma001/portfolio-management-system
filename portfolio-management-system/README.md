# Portfolio Management System

A Django-based learning project for recording investment transactions and viewing a simple portfolio summary.

## Features
- Add, view, and delete buy/sell transactions
- Track holdings and average purchase cost
- SQLite database by default; can be configured for MySQL
- Optional market-price lookup through `yfinance`
- Pandas/NumPy calculations and Matplotlib chart

> This is an educational portfolio tracker, not a brokerage platform or financial advice. Market data is optional and may be delayed or unavailable. It does not place trades.

## Tech stack
Python, Django, SQLite/MySQL, Pandas, NumPy, Matplotlib, optional yfinance.

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Optional market data
Install dependencies from `requirements.txt`. Enter a ticker such as `AAPL` in the quote form. If the data provider is unavailable, the app continues to work with transaction data.

## Database
SQLite works without configuration. For MySQL, create a database and set:
`DB_ENGINE=mysql`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` in your environment.

## Important
This is a starter implementation created to rebuild the project source. Review it, run it, and customize it before describing it as completed work on a resume.

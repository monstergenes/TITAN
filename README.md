# TITAN Trading & Portfolio Workstation

Initial desktop prototype built with Python and PySide6. The current version uses **demo/simulated data** and does not connect to a broker or provide live quotes.


## Setup (Windows PowerShell)

```powershell
cd TITAN
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## Current prototype
- Dark trading-terminal layout and sidebar navigation
- Overview dashboard with simulated account metrics
- Watchlist table with mock prices
- Holdings table with mock positions
- Portfolio view
- Risk overview placeholder


## Planned next modules
Market data provider, charting/timeframes, scanner filters, paper-trading engine, alerts, strategy backtesting, journal, database persistence, and broker integrations.

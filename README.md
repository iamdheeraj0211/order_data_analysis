# Active Product Sales Analysis using Matplotlib

Analyzes sales transaction data to find the **busiest hours of the day** for purchases, then visualizes them as a line chart.

## What it does

- Reads `Order_details-masked.csv` (columns: Name, Email, Product, Transaction Date)
- Extracts the hour from each transaction timestamp
- Prints a ranked table of purchase counts per hour
- Plots a line chart — *Sales Happening Per Hour (Spread Throughout The Week)*

---

## Do I need to install Python?

**Yes — Python is required.**

> Download Python from https://www.python.org/downloads/
> During install, tick **"Add Python to PATH"** before clicking Install.

---

## How to run

### Option 1 — Double-click (easiest)

Double-click **`start.bat`** — it sets everything up and runs the analysis automatically.

### Option 2 — Command line

```bash
python run.py
```

> First time only: run `start.bat` once to install the required packages, then use the command above anytime after that.

The chart opens in a window and the table prints in the terminal.

---

## Sharing this project

When sharing, **zip only these files** (skip `.venv` — it's large and won't work on another PC):

```
run.py
Order_details-masked.csv
README.md
requirements.txt
start.bat
```

The recipient installs Python once → runs `start.bat` → done.

---

## Files

| File | Purpose |
|------|---------|
| `run.py` | Main analysis script |
| `Order_details-masked.csv` | Sales data (masked personal info) |
| `requirements.txt` | List of required packages |
| `start.bat` | One-click setup and run script |
# order_data_analysis

# Finance Data Analyzer

A Python-based command-line tool for fetching, analyzing, and filtering fundamental stock data for the S&P 500 and individual equities. 

## Features
- **S&P 500 Ticker Scraper**: Retrieves the most up-to-date list of S&P 500 companies from Wikipedia.
- **Fundamental Scanner**: Downloads key financial ratios (P/E, PEG, P/B, Debt/Equity, ROE, etc.) for all S&P 500 companies via Yahoo Finance.
- **Value Investing Filter**: Scans downloaded S&P 500 data to identify undervalued stocks based on strict criteria (e.g., P/E < 20, PEG < 1.0, P/B < 3.0).
- **Individual Stock Analysis**: Generates a quick breakdown of fundamental metrics for any given ticker symbol.

## Installation

1. Clone this repository or download the files.
2. Install the necessary Python packages using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Simply run `main.py` to open the interactive command-line interface:
```bash
python main.py
```

From the menu, you can choose to:
1. Fetch all S&P 500 tickers.
2. Analyze an individual stock.
3. Perform a full scan of the S&P 500 (this takes some time to avoid rate-limiting).
4. Filter scan results for undervalued stocks.

## Disclaimer
This project is intended for educational purposes only. It is not financial advice.

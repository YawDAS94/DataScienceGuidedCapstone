# Financial Company Information App

A simple Python application that fetches and displays key financial metrics for any publicly traded company.

## Features

The app provides the following financial metrics:

- **Market Cap**: Current market capitalization
- **Revenue Growth (YoY)**: Year-over-year revenue growth percentage
- **Interest to EBIT Ratio**: Ratio of interest expenses to EBIT (Earnings Before Interest and Taxes)
- **EBITDA**: Earnings Before Interest, Taxes, Depreciation, and Amortization
- **P/E Ratio**: Price-to-Earnings ratio (trailing)
- **Profit Margin**: Net profit margin percentage
- **Return on Equity (ROE)**: Efficiency of equity usage
- **Debt-to-Equity**: Company's financial leverage
- **Current Ratio**: Short-term liquidity measure

## Installation

1. Make sure you have Python 3.8+ installed

2. Install dependencies using pipenv:
```bash
pipenv install
```

Or install yfinance directly with pip:
```bash
pip install yfinance
```

## Usage

Run the app with a stock ticker symbol:

```bash
python financial_app.py <TICKER>
```

### Examples

Get financial information for Apple:
```bash
python financial_app.py AAPL
```

Get financial information for Microsoft:
```bash
python financial_app.py MSFT
```

Get financial information for Google (Alphabet):
```bash
python financial_app.py GOOGL
```

Other examples:
```bash
python financial_app.py TSLA    # Tesla
python financial_app.py AMZN    # Amazon
python financial_app.py META    # Meta (Facebook)
python financial_app.py NVDA    # NVIDIA
```

## Sample Output

```
Fetching financial data for AAPL...

============================================================
  FINANCIAL INFORMATION: Apple Inc.
============================================================
Ticker: AAPL
Sector: Technology
Industry: Consumer Electronics

------------------------------------------------------------
  KEY FINANCIAL METRICS
------------------------------------------------------------
Market Cap...................................... $2.85T
Revenue Growth (YoY)............................ 5.23%
Interest to EBIT Ratio.......................... 0.0234
EBITDA.......................................... $123.45B
P/E Ratio (Trailing)............................ 28.50
Profit Margin................................... 25.31%
Return on Equity (ROE).......................... 147.25%
Debt-to-Equity.................................. 181.72
Current Ratio................................... 0.98
============================================================
```

## Understanding the Metrics

### Interest to EBIT Ratio
This metric shows what portion of a company's operating income (EBIT) is consumed by interest expenses. A lower ratio indicates that the company has a stronger ability to service its debt from operating income.

- **Low ratio (< 0.2)**: Strong ability to cover interest expenses
- **Moderate ratio (0.2 - 0.5)**: Adequate debt servicing capability
- **High ratio (> 0.5)**: May indicate financial stress

### Revenue Growth (YoY)
Year-over-year revenue growth shows how fast the company is growing its top line. Consistent positive growth is generally a good sign.

### Market Cap
Market capitalization represents the total value of all outstanding shares. It's calculated as: Share Price × Total Shares Outstanding.

### P/E Ratio
The Price-to-Earnings ratio indicates how much investors are willing to pay per dollar of earnings. Higher P/E can indicate growth expectations or overvaluation.

### Debt-to-Equity
This ratio measures financial leverage by comparing total liabilities to shareholder equity. Higher ratios indicate more debt relative to equity.

## Data Source

This app uses the yfinance library, which fetches data from Yahoo Finance. The data is provided as-is and may not always be complete or up-to-date.

## Limitations

- Requires an internet connection to fetch data
- Data availability depends on Yahoo Finance
- Some metrics may not be available for all companies
- Historical data accuracy depends on the data provider

## Troubleshooting

**Error: Unable to find data for ticker**
- Check that the ticker symbol is correct
- Ensure you have an internet connection
- Verify that the company is publicly traded

**Error: Module 'yfinance' not found**
- Install yfinance using: `pip install yfinance` or `pipenv install`

## License

This is a simple educational tool for viewing financial information.

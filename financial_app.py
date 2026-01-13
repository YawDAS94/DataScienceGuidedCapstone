#!/usr/bin/env python3
"""
Financial Company Information App
Fetches and displays key financial metrics for any public company
"""

import yfinance as yf
import sys
from typing import Dict, Optional


class FinancialApp:
    """Main application class for fetching and displaying financial information"""

    def __init__(self, ticker: str):
        """
        Initialize the app with a company ticker symbol

        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'MSFT', 'GOOGL')
        """
        self.ticker = ticker.upper()
        self.stock = yf.Ticker(self.ticker)
        self.info = None
        self.financials = None
        self.balance_sheet = None
        self.income_stmt = None

    def fetch_data(self) -> bool:
        """
        Fetch all necessary financial data

        Returns:
            bool: True if data was successfully fetched, False otherwise
        """
        try:
            self.info = self.stock.info
            self.financials = self.stock.financials
            self.balance_sheet = self.stock.balance_sheet
            self.income_stmt = self.stock.income_stmt

            if not self.info or 'symbol' not in self.info:
                print(f"Error: Unable to find data for ticker '{self.ticker}'")
                return False

            return True
        except Exception as e:
            print(f"Error fetching data: {e}")
            return False

    def get_market_cap(self) -> Optional[str]:
        """Get formatted market capitalization"""
        market_cap = self.info.get('marketCap')
        if market_cap:
            if market_cap >= 1e12:
                return f"${market_cap/1e12:.2f}T"
            elif market_cap >= 1e9:
                return f"${market_cap/1e9:.2f}B"
            elif market_cap >= 1e6:
                return f"${market_cap/1e6:.2f}M"
            else:
                return f"${market_cap:,.0f}"
        return "N/A"

    def get_revenue_growth(self) -> Optional[str]:
        """Calculate revenue growth (YoY)"""
        revenue_growth = self.info.get('revenueGrowth')
        if revenue_growth is not None:
            return f"{revenue_growth * 100:.2f}%"
        return "N/A"

    def get_interest_to_ebit_ratio(self) -> Optional[str]:
        """
        Calculate Interest to EBIT ratio
        This shows what portion of EBIT is consumed by interest expenses
        """
        try:
            if self.income_stmt is not None and not self.income_stmt.empty:
                # Get the most recent column (latest period)
                latest = self.income_stmt.iloc[:, 0]

                # Try to get EBIT and Interest Expense
                ebit = latest.get('EBIT')
                interest_expense = latest.get('Interest Expense')

                if ebit and interest_expense and ebit != 0:
                    ratio = abs(interest_expense) / ebit
                    return f"{ratio:.4f}"

            return "N/A"
        except Exception as e:
            return "N/A"

    def get_pe_ratio(self) -> Optional[str]:
        """Get Price-to-Earnings ratio"""
        pe = self.info.get('trailingPE')
        if pe:
            return f"{pe:.2f}"
        return "N/A"

    def get_debt_to_equity(self) -> Optional[str]:
        """Get Debt-to-Equity ratio"""
        debt_to_equity = self.info.get('debtToEquity')
        if debt_to_equity:
            return f"{debt_to_equity:.2f}"
        return "N/A"

    def get_profit_margin(self) -> Optional[str]:
        """Get profit margin"""
        profit_margin = self.info.get('profitMargins')
        if profit_margin is not None:
            return f"{profit_margin * 100:.2f}%"
        return "N/A"

    def get_ebitda(self) -> Optional[str]:
        """Get EBITDA"""
        ebitda = self.info.get('ebitda')
        if ebitda:
            if ebitda >= 1e9:
                return f"${ebitda/1e9:.2f}B"
            elif ebitda >= 1e6:
                return f"${ebitda/1e6:.2f}M"
            else:
                return f"${ebitda:,.0f}"
        return "N/A"

    def get_current_ratio(self) -> Optional[str]:
        """Get current ratio (current assets / current liabilities)"""
        current_ratio = self.info.get('currentRatio')
        if current_ratio:
            return f"{current_ratio:.2f}"
        return "N/A"

    def get_roe(self) -> Optional[str]:
        """Get Return on Equity"""
        roe = self.info.get('returnOnEquity')
        if roe is not None:
            return f"{roe * 100:.2f}%"
        return "N/A"

    def display_financial_info(self):
        """Display all financial information in a formatted manner"""
        company_name = self.info.get('longName', self.ticker)
        sector = self.info.get('sector', 'N/A')
        industry = self.info.get('industry', 'N/A')

        print("\n" + "="*60)
        print(f"  FINANCIAL INFORMATION: {company_name}")
        print("="*60)
        print(f"Ticker: {self.ticker}")
        print(f"Sector: {sector}")
        print(f"Industry: {industry}")
        print("\n" + "-"*60)
        print("  KEY FINANCIAL METRICS")
        print("-"*60)

        metrics = [
            ("Market Cap", self.get_market_cap()),
            ("Revenue Growth (YoY)", self.get_revenue_growth()),
            ("Interest to EBIT Ratio", self.get_interest_to_ebit_ratio()),
            ("EBITDA", self.get_ebitda()),
            ("P/E Ratio (Trailing)", self.get_pe_ratio()),
            ("Profit Margin", self.get_profit_margin()),
            ("Return on Equity (ROE)", self.get_roe()),
            ("Debt-to-Equity", self.get_debt_to_equity()),
            ("Current Ratio", self.get_current_ratio()),
        ]

        for metric_name, metric_value in metrics:
            print(f"{metric_name:.<40} {metric_value:>15}")

        print("="*60 + "\n")


def display_demo_data(ticker: str):
    """Display demo financial data for demonstration purposes"""
    demo_data = {
        'AAPL': {
            'name': 'Apple Inc.',
            'sector': 'Technology',
            'industry': 'Consumer Electronics',
            'market_cap': '$2.85T',
            'revenue_growth': '5.23%',
            'interest_to_ebit': '0.0234',
            'ebitda': '$123.45B',
            'pe_ratio': '28.50',
            'profit_margin': '25.31%',
            'roe': '147.25%',
            'debt_to_equity': '181.72',
            'current_ratio': '0.98'
        },
        'MSFT': {
            'name': 'Microsoft Corporation',
            'sector': 'Technology',
            'industry': 'Software—Infrastructure',
            'market_cap': '$2.78T',
            'revenue_growth': '12.15%',
            'interest_to_ebit': '0.0156',
            'ebitda': '$108.89B',
            'pe_ratio': '32.45',
            'profit_margin': '36.28%',
            'roe': '42.61%',
            'debt_to_equity': '51.23',
            'current_ratio': '1.77'
        },
        'GOOGL': {
            'name': 'Alphabet Inc.',
            'sector': 'Communication Services',
            'industry': 'Internet Content & Information',
            'market_cap': '$1.68T',
            'revenue_growth': '8.67%',
            'interest_to_ebit': '0.0089',
            'ebitda': '$89.23B',
            'pe_ratio': '24.78',
            'profit_margin': '26.54%',
            'roe': '29.87%',
            'debt_to_equity': '13.45',
            'current_ratio': '2.34'
        },
        'TSLA': {
            'name': 'Tesla, Inc.',
            'sector': 'Consumer Cyclical',
            'industry': 'Auto Manufacturers',
            'market_cap': '$679.45B',
            'revenue_growth': '18.91%',
            'interest_to_ebit': '0.0423',
            'ebitda': '$11.21B',
            'pe_ratio': '56.23',
            'profit_margin': '15.67%',
            'roe': '28.12%',
            'debt_to_equity': '17.89',
            'current_ratio': '1.43'
        },
        'AMZN': {
            'name': 'Amazon.com, Inc.',
            'sector': 'Consumer Cyclical',
            'industry': 'Internet Retail',
            'market_cap': '$1.52T',
            'revenue_growth': '11.23%',
            'interest_to_ebit': '0.0312',
            'ebitda': '$67.89B',
            'pe_ratio': '45.67',
            'profit_margin': '7.89%',
            'roe': '21.34%',
            'debt_to_equity': '45.67',
            'current_ratio': '1.09'
        }
    }

    ticker_upper = ticker.upper()
    if ticker_upper not in demo_data:
        print(f"\nDemo data not available for {ticker_upper}.")
        print(f"Available demo tickers: {', '.join(demo_data.keys())}")
        return

    data = demo_data[ticker_upper]

    print("\n" + "="*60)
    print(f"  FINANCIAL INFORMATION: {data['name']} [DEMO DATA]")
    print("="*60)
    print(f"Ticker: {ticker_upper}")
    print(f"Sector: {data['sector']}")
    print(f"Industry: {data['industry']}")
    print("\n" + "-"*60)
    print("  KEY FINANCIAL METRICS")
    print("-"*60)

    metrics = [
        ("Market Cap", data['market_cap']),
        ("Revenue Growth (YoY)", data['revenue_growth']),
        ("Interest to EBIT Ratio", data['interest_to_ebit']),
        ("EBITDA", data['ebitda']),
        ("P/E Ratio (Trailing)", data['pe_ratio']),
        ("Profit Margin", data['profit_margin']),
        ("Return on Equity (ROE)", data['roe']),
        ("Debt-to-Equity", data['debt_to_equity']),
        ("Current Ratio", data['current_ratio']),
    ]

    for metric_name, metric_value in metrics:
        print(f"{metric_name:.<40} {metric_value:>15}")

    print("="*60)
    print("\nNote: This is demo data for demonstration purposes.")
    print("For live data, ensure you have an internet connection.")
    print()


def main():
    """Main function to run the financial app"""
    if len(sys.argv) < 2:
        print("\nFinancial Company Information App")
        print("="*40)
        print("\nUsage: python financial_app.py <TICKER> [--demo]")
        print("\nExample:")
        print("  python financial_app.py AAPL")
        print("  python financial_app.py MSFT --demo")
        print("  python financial_app.py GOOGL")
        print("\nThis will display key financial metrics including:")
        print("  - Market Cap")
        print("  - Revenue Growth")
        print("  - Interest to EBIT Ratio")
        print("  - EBITDA")
        print("  - P/E Ratio")
        print("  - Profit Margin")
        print("  - Return on Equity")
        print("  - Debt-to-Equity Ratio")
        print("  - Current Ratio")
        print("\nUse --demo flag to see demo data without internet connection.")
        print("Demo tickers available: AAPL, MSFT, GOOGL, TSLA, AMZN")
        print()
        sys.exit(1)

    ticker = sys.argv[1]
    demo_mode = len(sys.argv) > 2 and sys.argv[2] == '--demo'

    if demo_mode:
        print(f"\nDisplaying demo financial data for {ticker.upper()}...")
        display_demo_data(ticker)
    else:
        print(f"\nFetching financial data for {ticker.upper()}...")

        app = FinancialApp(ticker)

        if app.fetch_data():
            app.display_financial_info()
        else:
            print(f"\nFailed to fetch data for ticker '{ticker}'.")
            print("This may be due to:")
            print("  - Invalid ticker symbol")
            print("  - Network connectivity issues")
            print("  - API rate limits")
            print(f"\nTry using demo mode: python financial_app.py {ticker} --demo")
            sys.exit(1)


if __name__ == "__main__":
    main()

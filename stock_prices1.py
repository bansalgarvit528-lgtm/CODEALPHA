import csv
from datetime import datetime
import yfinance as yf
import pandas as pd


class StockPortfolioTracker:

    def __init__(self):
        self.portfolio = []
        self.custom_stocks = {}

        self.available_stocks = {

            # US Stocks
            "AAPL": "Apple",
            "MSFT": "Microsoft",
            "GOOGL": "Google",
            "AMZN": "Amazon",
            "TSLA": "Tesla",
            "META": "Meta",
            "NVDA": "NVIDIA",
            "NFLX": "Netflix",
            "AMD": "AMD",
            "INTC": "Intel",
            "IBM": "IBM",
            "ORCL": "Oracle",
            "CSCO": "Cisco",
            "ADBE": "Adobe",
            "CRM": "Salesforce",
            "PYPL": "PayPal",
            "UBER": "Uber",
            "DIS": "Disney",
            "WMT": "Walmart",
            "KO": "Coca-Cola",
            "PEP": "PepsiCo",
            "JPM": "JP Morgan",
            "BAC": "Bank of America",
            "GS": "Goldman Sachs",
            "V": "Visa",
            "MA": "Mastercard",
            "COST": "Costco",
            "MCD": "McDonald's",
            "NKE": "Nike",

            # Indian Stocks
            "RELIANCE": "Reliance Industries",
            "TCS": "Tata Consultancy Services",
            "INFY": "Infosys",
            "HDFCBANK": "HDFC Bank",
            "ICICIBANK": "ICICI Bank",
            "SBIN": "State Bank of India",
            "ITC": "ITC",
            "WIPRO": "Wipro",
            "LT": "Larsen & Toubro",
            "AXISBANK": "Axis Bank",
            "KOTAKBANK": "Kotak Mahindra Bank",
            "MARUTI": "Maruti Suzuki",
            "BAJFINANCE": "Bajaj Finance",
            "BHARTIARTL": "Bharti Airtel",
            "TATAMOTORS": "Tata Motors",
            "SUNPHARMA": "Sun Pharma",
            "ADANIENT": "Adani Enterprises",
            "ADANIPORTS": "Adani Ports",
            "POWERGRID": "Power Grid",
            "HCLTECH": "HCL Technologies",
            "ULTRACEMCO": "UltraTech Cement",
            "ASIANPAINT": "Asian Paints",
            "TITAN": "Titan",
            "NESTLEIND": "Nestle India",
            "HINDUNILVR": "Hindustan Unilever",
            "TECHM": "Tech Mahindra",
            "ONGC": "ONGC",
            "NTPC": "NTPC",
            "TATASTEEL": "Tata Steel",
            "CIPLA": "Cipla",
            "DRREDDY": "Dr. Reddy's",
            "ZOMATO": "Zomato",
            "IRCTC": "IRCTC",
            "PAYTM": "Paytm"
        }

    def show_available_stocks(self):

        print("\n========== AVAILABLE STOCKS ==========\n")

        count = 1

        for symbol, company in self.available_stocks.items():
            print(f"{count:2}. {symbol:<15} {company}")
            count += 1

    def fetch_stock_price(self, symbol):

        symbol = symbol.upper().strip()

        if symbol in self.custom_stocks:
            return self.custom_stocks[symbol], symbol

        if "." in symbol:
            symbols = [symbol]
        else:
            symbols = [
                symbol + ".NS",
                symbol + ".BO",
                symbol
            ]

        for stock_symbol in symbols:

            try:
                stock = yf.Ticker(stock_symbol)

                data = stock.history(period="5d")

                if not data.empty:
                    price = round(
                        float(data["Close"].iloc[-1]), 2
                    )

                    return price, stock_symbol

            except:
                pass

        return None, None

    def check_live_price(self):

        symbol = input(
            "\nEnter stock symbol: "
        ).upper()

        price, final_symbol = self.fetch_stock_price(
            symbol
        )

        if price is None:
            print("Stock not found.")
        else:
            print(
                f"\n{final_symbol} Current Price = {price}"
            )

    def add_custom_stock(self):

        symbol = input(
            "Enter stock symbol: "
        ).upper()

        try:
            price = float(
                input("Enter stock price: ")
            )

            self.custom_stocks[symbol] = price

            print(
                f"{symbol} added successfully."
            )

        except:
            print("Invalid price.")

    def add_stock(self):

        symbol = input(
            "\nEnter stock symbol: "
        ).upper()

        price, final_symbol = self.fetch_stock_price(
            symbol
        )

        if price is None:

            choice = input(
                "Stock not found. Add custom stock? (y/n): "
            ).lower()

            if choice == "y":

                try:
                    price = float(
                        input("Enter stock price: ")
                    )

                    final_symbol = symbol

                    self.custom_stocks[
                        final_symbol
                    ] = price

                except:
                    print("Invalid price.")
                    return

            else:
                return

        try:

            quantity = int(
                input("Enter quantity: ")
            )

            investment = round(
                price * quantity,
                2
            )

            stock_data = {
                "symbol": final_symbol,
                "quantity": quantity,
                "buy_price": price,
                "investment": investment,
                "date": datetime.now().strftime(
                    "%d-%m-%Y %H:%M"
                )
            }

            self.portfolio.append(stock_data)

            print(
                "Stock added successfully."
            )

        except:
            print("Invalid quantity.")

    def view_portfolio(self):

        if len(self.portfolio) == 0:
            print("\nPortfolio is empty.")
            return

        total = 0

        print("\n========== PORTFOLIO ==========")

        for stock in self.portfolio:

            total += stock["investment"]

            print(f"""
Stock      : {stock['symbol']}
Quantity   : {stock['quantity']}
Buy Price  : {stock['buy_price']}
Investment : {stock['investment']}
Date       : {stock['date']}
--------------------------------
""")

        print(
            f"Total Investment = {round(total,2)}"
        )

    def portfolio_summary(self):

        if len(self.portfolio) == 0:
            print("Portfolio is empty.")
            return

        total_investment = 0
        current_value = 0

        print("\n========== SUMMARY ==========")

        for stock in self.portfolio:

            live_price, symbol = (
                self.fetch_stock_price(
                    stock["symbol"]
                )
            )

            if live_price is None:
                continue

            current_stock_value = (
                live_price *
                stock["quantity"]
            )

            profit = (
                current_stock_value -
                stock["investment"]
            )

            total_investment += (
                stock["investment"]
            )

            current_value += (
                current_stock_value
            )

            print(f"""
Stock       : {stock['symbol']}
Buy Price   : {stock['buy_price']}
Live Price  : {live_price}
Quantity    : {stock['quantity']}
Profit/Loss : {round(profit,2)}
--------------------------------
""")

        total_profit = (
            current_value -
            total_investment
        )

        print(
            f"Total Investment : {round(total_investment,2)}"
        )
        print(
            f"Current Value    : {round(current_value,2)}"
        )
        print(
            f"Net Profit/Loss  : {round(total_profit,2)}"
        )

    def save_txt(self):

        if not self.portfolio:
            print("Portfolio is empty.")
            return

        with open(
            "portfolio.txt",
            "w"
        ) as file:

            file.write(
                "STOCK PORTFOLIO REPORT\n\n"
            )

            for stock in self.portfolio:
                file.write(
                    str(stock) + "\n"
                )

        print("TXT report saved.")

    def save_csv(self):

        if not self.portfolio:
            print("Portfolio is empty.")
            return

        with open(
            "portfolio.csv",
            "w",
            newline=""
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "symbol",
                    "quantity",
                    "buy_price",
                    "investment",
                    "date"
                ]
            )

            writer.writeheader()
            writer.writerows(
                self.portfolio
            )

        print("CSV report saved.")

    def save_excel(self):

        if not self.portfolio:
            print("Portfolio is empty.")
            return

        try:

            df = pd.DataFrame(
                self.portfolio
            )

            df.to_excel(
                "portfolio.xlsx",
                index=False,
                engine="openpyxl"
            )

            print(
                "Excel report saved."
            )

        except Exception as e:
            print("Error:", e)

    def menu(self):

        while True:

            print("""
===================================
    STOCK PORTFOLIO TRACKER
===================================

1. Show Available Stocks
2. Check Live Stock Price
3. Add Stock To Portfolio
4. View Portfolio
5. Portfolio Summary
6. Save TXT Report
7. Save CSV Report
8. Save Excel Report
9. Add Custom Stock
10. Exit

===================================
""")

            choice = input(
                "Enter choice: "
            )

            if choice == "1":
                self.show_available_stocks()

            elif choice == "2":
                self.check_live_price()

            elif choice == "3":
                self.add_stock()

            elif choice == "4":
                self.view_portfolio()

            elif choice == "5":
                self.portfolio_summary()

            elif choice == "6":
                self.save_txt()

            elif choice == "7":
                self.save_csv()

            elif choice == "8":
                self.save_excel()

            elif choice == "9":
                self.add_custom_stock()

            elif choice == "10":
                print(
                    "Thank you for using the application."
                )
                break

            else:
                print("Invalid choice.")


app = StockPortfolioTracker()
app.menu()
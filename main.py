import sys
from get_tickers import get_tickers
from get_sp500 import analyze_sp500
from get_stock_individual import generar_hoja_ratios
from undervalued_stocks import buscar_acciones_infravaloradas

def main():
    while True:
        print("\n--- Finance Data Analyzer ---")
        print("1. Get all tickers in SP500 and save in tickers.csv")
        print("2. Get fundamental data for an individual stock")
        print("3. Scan entire S&P 500 for fundamental data (takes time)")
        print("4. Find undervalued stocks from S&P 500 scan data")
        print("5. Exit")
        
        option = input("Please enter your option: ")
        
        if option == "1":
            get_tickers()
        elif option == "2":
            ticker = input("Enter stock ticker (e.g., AAPL): ").upper()
            if ticker:
                generar_hoja_ratios(ticker)
        elif option == "3":
            analyze_sp500()
        elif option == "4":
            buscar_acciones_infravaloradas()
        elif option == "5":
            print("Exiting. Have a great day!")
            sys.exit(0)
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
import yfinance as yf
import pandas as pd
import time

def obtener_tickers_sp500():
    url = 'https://en.wikipedia.org/wiki/List_of_S%26P_500_companies'
    tables = pd.read_html(url)
    df = tables[0]
    tickers = df['Symbol'].str.replace('.', '-', regex=False).tolist()
    return tickers

def obtener_ratios(ticker):
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        data = {
            'Symbol': ticker,
            'Price': info.get('currentPrice'),
            'Market_Cap': info.get('marketCap'),
            'PE_Trailing': info.get('trailingPE'),
            'PE_Forward': info.get('forwardPE'),
            'PEG_Ratio': info.get('pegRatio'),
            'Price_to_Book': info.get('priceToBook'),
            'ROE': info.get('returnOnEquity'),
            'Profit_Margin': info.get('profitMargins'),
            'Debt_to_Equity': info.get('debtToEquity'),
            'Current_Ratio': info.get('currentRatio'),
            'Dividend_Yield': info.get('dividendYield'),
            'Sector': info.get('sector'),
            'Industry': info.get('industry')
        }
        return data
    except Exception as e:
        print(f"Error getting data for {ticker}: {e}")
        return None

def analyze_sp500():
    print("Starting S&P 500 scan...")
    tickers = obtener_tickers_sp500()
    print(f"Found {len(tickers)} companies.")
    
    resultados = []
    
    for i, ticker in enumerate(tickers):
        print(f"[{i+1}/{len(tickers)}] Analyzing {ticker}...", end=" ")
        
        datos = obtener_ratios(ticker)
        
        if datos:
            resultados.append(datos)
            print("OK")
        else:
            print("Failed")
            
        time.sleep(1)

    df_resultados = pd.DataFrame(resultados)
    df_resultados.dropna(subset=['Price'], inplace=True)
    
    csv_filename = 'sp500_fundamental_analysis.csv'
    df_resultados.to_csv(csv_filename, index=False)
    print(f"\nSaved fundamental analysis to: {csv_filename}")

if __name__ == '__main__':
    analyze_sp500()
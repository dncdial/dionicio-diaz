import yfinance as yf
import pandas as pd

def generar_hoja_ratios(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info
    
    data = {
        'Ratio': [
            'Current Price', 
            'Trailing P/E', 
            'Forward P/E', 
            'PEG Ratio', 
            'Price-to-Book (P/B)', 
            'ROE', 
            'Net Margin', 
            'Debt/Equity', 
            'Current Ratio'
        ],
        'Value': [
            info.get('currentPrice', 'N/A'),
            info.get('trailingPE', 'N/A'),
            info.get('forwardPE', 'N/A'),
            info.get('pegRatio', 'N/A'),
            info.get('priceToBook', 'N/A'),
            f"{info.get('returnOnEquity', 0) * 100:.2f}%" if info.get('returnOnEquity') else "N/A",
            f"{info.get('profitMargins', 0) * 100:.2f}%" if info.get('profitMargins') else "N/A",
            info.get('debtToEquity', 'N/A'),
            info.get('currentRatio', 'N/A')
        ],
        'Basic Interpretation': [
            'Current market value',
            '< 15 (Cheap) | > 25 (Growth)',
            'Future market expectation',
            '< 1 (Undervalued) | > 2 (Overvalued)',
            '< 1 (Bargain) | > 3 (High quality/Expensive)',
            '> 15% is excellent',
            '% of profit per dollar sold',
            '< 1.0 is ideal',
            '> 1.5 is safe | < 1.0 liquidity risk'
        ]
    }
    
    df = pd.DataFrame(data)
    nombre_archivo = f"Fundamental_Analysis_{ticker}.csv"
    df.to_csv(nombre_archivo, index=False, encoding='utf-8-sig')
    
    print(f"Generated spreadsheet: {nombre_archivo}")
    return df

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        generar_hoja_ratios(sys.argv[1])
    else:
        print("Please provide a ticker symbol.")
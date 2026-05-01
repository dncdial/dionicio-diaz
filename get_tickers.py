import pandas as pd
import io
import urllib.request
from datetime import date

def get_tickers() -> list[str]:
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request) as response:
        html = response.read().decode("utf-8")
        
    df = pd.read_html(io.StringIO(html))[0]
    today = str(date.today())
    dfname = f"tickers-{today}.csv"
    print(f"Saved tickers to {dfname}")
    df.to_csv(dfname, index=False)
    
    tickers = df["Symbol"].str.replace(".", "-", regex=False).tolist()
    return sorted(tickers)

if __name__ == "__main__":
    get_tickers()
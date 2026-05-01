import pandas as pd

def buscar_acciones_infravaloradas(archivo_csv='sp500_fundamental_analysis.csv'):
    print("Analyzing data for undervalued stocks...")
    try:
        df = pd.read_csv(archivo_csv, sep=',')
        
        columnas_clave = ['PE_Trailing', 'PEG_Ratio', 'Price_to_Book', 'Debt_to_Equity']
        df_limpio = df.dropna(subset=columnas_clave).copy()
        
        filtro_per = df_limpio['PE_Trailing'] < 20
        filtro_peg = df_limpio['PEG_Ratio'] < 1.0
        filtro_pb = df_limpio['Price_to_Book'] < 3.0
        filtro_deuda = df_limpio['Debt_to_Equity'] < 1.0
        
        df_undervalued = df_limpio[filtro_per & filtro_pb & filtro_deuda]
        df_undervalued = df_undervalued.sort_values(by='PEG_Ratio')
        
        print(f"Found {len(df_undervalued)} stocks meeting criteria.\n")
        
        if not df_undervalued.empty:
            columnas_mostrar = ['Symbol', 'Sector', 'PE_Trailing', 'PEG_Ratio', 'Price_to_Book', 'Debt_to_Equity']
            
            print("Top Undervalued Stocks:")
            print("-" * 70)
            print(df_undervalued[columnas_mostrar].to_string(index=False))
            print("-" * 70)
            
            archivo_salida = 'undervalued_stocks_sp500.csv'
            df_undervalued.to_csv(archivo_salida, index=False)
            print(f"Saved candidates list to: '{archivo_salida}'")
        else:
            print("No stocks met all criteria today.")
            
        return df_undervalued
        
    except FileNotFoundError:
        print(f"Error: File '{archivo_csv}' not found.")
        print("Make sure to run the S&P 500 scanner first.")
        return None

if __name__ == '__main__':
    buscar_acciones_infravaloradas()
import pandas as pd

def calcola_esposizione_portafoglio(pesi_etf, output_filename="portafoglio_totale.csv"):
    """
    Legge i file puliti, applica il peso dell'ETF e salva l'esposizione totale in un nuovo CSV.
    """
    dfs = []
    
    # Mappa i ticker ai rispettivi file puliti
    file_map = {
        'VWCE': 'clean_data/clean_VWCE.csv',
        'EIMI': 'clean_data/clean_EIMI.csv',
        'MEUD': 'clean_data/clean_MEUD.csv',
        'VGEK': 'clean_data/clean_VGEK.csv',
        'VJPA': 'clean_data/clean_VJPA.csv'
    }
    
    for ticker, peso in pesi_etf.items():
        try:
            df = pd.read_csv(file_map[ticker])
            # Moltiplichiamo l'esposizione interna dell'ETF per il suo peso nel portafoglio
            df['Percentuale'] = df['Percentuale'] * peso
            dfs.append(df)
        except FileNotFoundError:
            print(f"Errore: Il file {file_map[ticker]} non è stato trovato.")
            return
            
    # Uniamo tutti i dataframe
    df_totale = pd.concat(dfs, ignore_index=True)
    
    # Raggruppiamo per nazione sommandone i pesi
    portafoglio = df_totale.groupby('Regione')['Percentuale'].sum().reset_index()
    
    # Ordiniamo in modo decrescente (dalla nazione con esposizione maggiore alla minore)
    portafoglio = portafoglio.sort_values(by='Percentuale', ascending=False)
    
    # Arrotondiamo a due decimali
    portafoglio['Percentuale'] = portafoglio['Percentuale'].round(2)
    
    # Salviamo il risultato nel nuovo file CSV
    portafoglio.to_csv(output_filename, index=False)
    print(f"Calcolo completato! Il file '{output_filename}' è stato generato con successo.")

if __name__ == "__main__":
    # IMPOSTA QUI I PESI REALI DEL TUO PORTAFOGLIO
    pesi_portafoglio = {
        'VWCE': 0.40,
        'MEUD': 0.20,
        'EIMI': 0.10,
        'VGEK': 0.20,
        'VJPA': 0.10
    }
    
    calcola_esposizione_portafoglio(pesi_portafoglio)
import pandas as pd
import os

def remove_old_files(file_list):
    """Elimina i file vecchi se esistono."""
    for file_path in file_list:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"[Info] File vecchio rimosso: {file_path}")

def normalizza_nomi(df):
    """
    Rimuove gli spazi vuoti, unifica le nomenclature e raggruppa eventuali doppioni interni.
    """
    # Rimuove spazi vuoti iniziali o finali
    df['Regione'] = df['Regione'].astype(str).str.strip()
    
    # Dizionario delle correzioni
    correzioni = {
        "Stati Uniti d'America": "Stati Uniti",
        "Regno unito": "Regno Unito",
        "Corea": "Corea del Sud",
        "Dinamarca": "Danimarca",
        "Sud Africa": "Sudafrica",
        "Tailandia": "Thailandia"
    }
    
    # Applica le correzioni dei nomi
    df['Regione'] = df['Regione'].replace(correzioni)
    
    # Raggruppa sommando le percentuali (nel caso la rinominazione crei doppioni nello stesso file)
    df = df.groupby('Regione')['Percentuale'].sum().reset_index()
    
    return df

def clean_vwce(file_path):
    # Vanguard: i dati veri e propri iniziano alla riga 6 (indice 5)
    df = pd.read_csv(file_path, skiprows=5, sep=';')
    df = df.dropna(subset=['Nazione', 'Fondo'])
    df['Fondo'] = df['Fondo'].astype(str).str.replace('%', '').str.replace(',', '.').astype(float)
    
    clean_df = df[['Nazione', 'Fondo']].copy()
    clean_df.columns = ['Regione', 'Percentuale']
    
    # Normalizzazione
    clean_df = normalizza_nomi(clean_df)
    
    # Arrotondamento per pulizia visiva
    clean_df['Percentuale'] = clean_df['Percentuale'].round(2)
    
    clean_df.to_csv('clean_data/clean_VWCE.csv', index=False)
    return clean_df

def clean_eimi(file_path):
    # iShares: i dati iniziano alla riga 3 (indice 2)
    df = pd.read_csv(file_path, skiprows=2)
    df = df.dropna(subset=['Area Geografica', 'Ponderazione (%)'])
    
    # Rimuoviamo la riga con il trattino (liquidità/derivati non classificati)
    df = df[df['Area Geografica'] != '-']
    
    # Pulizia delle percentuali
    df['Ponderazione (%)'] = df['Ponderazione (%)'].astype(str).str.replace(',', '.').astype(float)
    
    # Raggruppiamo per nazione sommandone il peso
    grouped = df.groupby('Area Geografica')['Ponderazione (%)'].sum().reset_index()
    grouped.columns = ['Regione', 'Percentuale']
    
    # Normalizzazione
    grouped = normalizza_nomi(grouped)
    
    # Arrotondiamo e rimuoviamo eventuali nazioni con peso a 0.0
    grouped['Percentuale'] = grouped['Percentuale'].round(2)
    grouped = grouped[grouped['Percentuale'] != 0.0]
    
    grouped.to_csv('clean_data/clean_EIMI.csv', index=False)
    return grouped

def clean_meud(file_path):
    # Amundi: l'intestazione della tabella è alla riga 17
    df = pd.read_csv(file_path, skiprows=16, sep=';', header=None)
    df = df.iloc[:, [1, 2]]
    df.columns = ['Regione', 'Percentuale']
    
    df = df.dropna(subset=['Regione', 'Percentuale'])
    df = df[~df['Regione'].astype(str).str.contains('Paesi|Fonte', na=False, case=False)]
    
    df['Percentuale'] = df['Percentuale'].astype(str).str.replace('%', '').str.strip().str.replace(',', '.').astype(float)
    
    # Normalizzazione
    df = normalizza_nomi(df)
    
    df['Percentuale'] = df['Percentuale'].round(2)
    df.to_csv('clean_data/clean_MEUD.csv', index=False)
    return df

if __name__ == "__main__":
    # 0. Crea la directory di output se non esiste
    os.makedirs('clean_data', exist_ok=True)
    
    # 1. Definisci i nomi dei file di output aggiornati
    output_files = [
        'clean_data/clean_VWCE.csv', 
        'clean_data/clean_EIMI.csv', 
        'clean_data/clean_MEUD.csv'
    ]
    
    # 2. Rimuovi i file vecchi
    remove_old_files(output_files)
    
    # 3. Genera i file nuovi
    print("Inizio la pulizia dei nuovi CSV e normalizzazione dei nomi...")
    clean_vwce('data/VWCE.csv')
    clean_eimi('data/EIMI.csv')
    clean_meud('data/MEUD.csv')
    
    print("Pulizia completata con successo! I nuovi file clean_*.csv sono pronti nella cartella 'clean_data/'.")
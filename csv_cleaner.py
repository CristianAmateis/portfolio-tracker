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
    df['Regione'] = df['Regione'].astype(str).str.strip()
    
    correzioni = {
        "Stati Uniti d'America": "Stati Uniti",
        "Regno unito": "Regno Unito",
        "Corea": "Corea del Sud",
        "Dinamarca": "Danimarca",
        "Sud Africa": "Sudafrica",
        "Tailandia": "Thailandia"
    }
    
    df['Regione'] = df['Regione'].replace(correzioni)
    df = df.groupby('Regione')['Percentuale'].sum().reset_index()
    return df

def clean_vwce(file_path):
    df = pd.read_csv(file_path, skiprows=5, sep=';')
    df = df.dropna(subset=['Nazione', 'Fondo'])
    df['Fondo'] = df['Fondo'].astype(str).str.replace('%', '').str.replace(',', '.').astype(float)
    
    clean_df = df[['Nazione', 'Fondo']].copy()
    clean_df.columns = ['Regione', 'Percentuale']
    clean_df = normalizza_nomi(clean_df)
    clean_df['Percentuale'] = clean_df['Percentuale'].round(2)
    
    clean_df.to_csv('clean_data/clean_VWCE.csv', index=False)
    return clean_df

def clean_vgek(file_path):
    df = pd.read_csv(file_path, skiprows=5, sep=';')
    df = df.dropna(subset=['Nazione', 'Fondo'])
    df['Fondo'] = df['Fondo'].astype(str).str.replace('%', '').str.replace(',', '.').astype(float)
    
    clean_df = df[['Nazione', 'Fondo']].copy()
    clean_df.columns = ['Regione', 'Percentuale']
    clean_df = normalizza_nomi(clean_df)
    clean_df['Percentuale'] = clean_df['Percentuale'].round(2)
    
    clean_df.to_csv('clean_data/clean_VGEK.csv', index=False)
    return clean_df

def clean_vjpa(file_path):
    df = pd.read_csv(file_path, skiprows=5, sep=';')
    df = df.dropna(subset=['Nazione', 'Fondo'])
    df['Fondo'] = df['Fondo'].astype(str).str.replace('%', '').str.replace(',', '.').astype(float)
    
    clean_df = df[['Nazione', 'Fondo']].copy()
    clean_df.columns = ['Regione', 'Percentuale']
    clean_df = normalizza_nomi(clean_df)
    clean_df['Percentuale'] = clean_df['Percentuale'].round(2)
    
    clean_df.to_csv('clean_data/clean_VJPA.csv', index=False)
    return clean_df

def clean_eimi(file_path):
    df = pd.read_csv(file_path, skiprows=2)
    df = df.dropna(subset=['Area Geografica', 'Ponderazione (%)'])
    df = df[df['Area Geografica'] != '-']
    
    df['Ponderazione (%)'] = df['Ponderazione (%)'].astype(str).str.replace(',', '.').astype(float)
    
    grouped = df.groupby('Area Geografica')['Ponderazione (%)'].sum().reset_index()
    grouped.columns = ['Regione', 'Percentuale']
    grouped = normalizza_nomi(grouped)
    
    grouped['Percentuale'] = grouped['Percentuale'].round(2)
    grouped = grouped[grouped['Percentuale'] != 0.0]
    
    grouped.to_csv('clean_data/clean_EIMI.csv', index=False)
    return grouped

def clean_meud(file_path):
    df = pd.read_csv(file_path, skiprows=16, sep=';', header=None)
    df = df.iloc[:, [1, 2]]
    df.columns = ['Regione', 'Percentuale']
    
    df = df.dropna(subset=['Regione', 'Percentuale'])
    df = df[~df['Regione'].astype(str).str.contains('Paesi|Fonte', na=False, case=False)]
    
    df['Percentuale'] = df['Percentuale'].astype(str).str.replace('%', '').str.strip().str.replace(',', '.').astype(float)
    df = normalizza_nomi(df)
    df['Percentuale'] = df['Percentuale'].round(2)
    
    df.to_csv('clean_data/clean_MEUD.csv', index=False)
    return df

if __name__ == "__main__":
    os.makedirs('clean_data', exist_ok=True)
    
    output_files = [
        'clean_data/clean_VWCE.csv', 
        'clean_data/clean_EIMI.csv', 
        'clean_data/clean_MEUD.csv',
        'clean_data/clean_VGEK.csv',
        'clean_data/clean_vjpa.csv'
    ]
    
    remove_old_files(output_files)
    
    print("Inizio la pulizia dei nuovi CSV e normalizzazione dei nomi...")
    clean_vwce('data/VWCE.csv')
    clean_eimi('data/EIMI.csv')
    clean_meud('data/MEUD.csv')
    clean_vgek('data/VGEK.csv')
    clean_vjpa('data/vjpa.csv')
    
    print("Pulizia completata con successo! I nuovi file clean_*.csv sono pronti nella cartella 'clean_data/'.")
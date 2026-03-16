import pandas as pd
import os


def remove_old_files(folder='clean_data'):
    """Remove existing CSV files in the output folder."""
    if os.path.exists(folder):
        for file in os.listdir(folder):
            if file.endswith('.csv'):
                os.remove(os.path.join(folder, file))
                print(f"[Info] File rimosso: {file}")


def normalizza_nomi(df):
    """Normalize country names and aggregate percentages."""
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


def clean_vanguard_c(file_path, output_name):
    """Clean Vanguard country exposure files."""
    df = pd.read_csv(file_path, skiprows=5, sep=';')

    if 'Nazione' not in df.columns:
        df = pd.read_csv(file_path, skiprows=5, sep=',')

    df = df.dropna(subset=['Nazione', 'Fondo'])
    df['Fondo'] = df['Fondo'].astype(str).str.replace('%', '', regex=False).str.replace(',', '.', regex=False).astype(float)
    clean_df = df[['Nazione', 'Fondo']].copy()
    clean_df.columns = ['Regione', 'Percentuale']
    clean_df = normalizza_nomi(clean_df)
    clean_df['Percentuale'] = clean_df['Percentuale'].round(4)
    clean_df.to_csv(f'clean_data/clean_{output_name}_c.csv', index=False)


def clean_eimi_c(file_path):
    """Clean EIMI country exposure file."""
    df = pd.read_csv(file_path, skiprows=2)
    df = df.dropna(subset=['Area Geografica', 'Ponderazione (%)'])
    df = df[df['Area Geografica'] != '-']
    df['Ponderazione (%)'] = df['Ponderazione (%)'].astype(str).str.replace(',', '.', regex=False).astype(float)
    grouped = df.groupby('Area Geografica')['Ponderazione (%)'].sum().reset_index()
    grouped.columns = ['Regione', 'Percentuale']
    grouped = normalizza_nomi(grouped)
    grouped['Percentuale'] = grouped['Percentuale'].round(4)
    grouped = grouped[grouped['Percentuale'] != 0.0]
    grouped.to_csv('clean_data/clean_eimi_c.csv', index=False)


def clean_meud_c(file_path):
    """Clean MEUD country exposure file."""
    df = pd.read_csv(file_path, skiprows=16, sep=';', header=None)
    df = df.iloc[:, [1, 2]]
    df.columns = ['Regione', 'Percentuale']
    df = df.dropna(subset=['Regione', 'Percentuale'])
    df = df[~df['Regione'].astype(str).str.contains('Paesi|Fonte', na=False, case=False)]
    df['Percentuale'] = df['Percentuale'].astype(str).str.replace('%', '', regex=False).str.strip().str.replace(',', '.', regex=False).astype(float)
    df = normalizza_nomi(df)
    df['Percentuale'] = df['Percentuale'].round(4)
    df.to_csv('clean_data/clean_meud_c.csv', index=False)


def clean_vanguard_h(file_path, output_name):
    """Clean Vanguard holdings files."""
    df = pd.read_csv(file_path, skiprows=6)
    df = df[['Ticker', 'Nome delle partecipazioni', '% del valore di mercato']].copy()
    df.columns = ['Ticker', 'Nome', 'Percentuale']
    df = df.dropna(subset=['Nome', 'Percentuale'])
    df['Ticker'] = df['Ticker'].fillna(df['Nome'])
    df['Percentuale'] = df['Percentuale'].astype(str).str.replace('%', '', regex=False).str.replace(',', '.', regex=False).astype(float)
    df['Percentuale'] = df['Percentuale'].round(4)
    df.to_csv(f'clean_data/clean_{output_name}_h.csv', index=False)


def clean_eimi_h(file_path):
    """Clean EIMI holdings file."""
    df = pd.read_csv(file_path, skiprows=2)
    df = df[['Ticker dell\'emittente', 'Nome', 'Ponderazione (%)']].copy()
    df.columns = ['Ticker', 'Nome', 'Percentuale']
    df = df.dropna(subset=['Nome', 'Percentuale'])
    df['Ticker'] = df['Ticker'].fillna(df['Nome'])
    df['Percentuale'] = df['Percentuale'].astype(str).str.replace(',', '.', regex=False).astype(float)
    df['Percentuale'] = df['Percentuale'].round(4)
    df.to_csv('clean_data/clean_eimi_h.csv', index=False)


def clean_meud_h(file_path):
    """Clean MEUD holdings file."""
    df = pd.read_csv(file_path, skiprows=19)
    df = df[['Codice ISIN', 'Nome', 'Peso']].copy()
    df.columns = ['Ticker', 'Nome', 'Percentuale']
    df = df.dropna(subset=['Nome', 'Percentuale'])
    df['Ticker'] = df['Ticker'].fillna(df['Nome'])
    df['Percentuale'] = df['Percentuale'].astype(str).str.replace('%', '', regex=False).str.strip().str.replace(',', '.', regex=False).astype(float)
    df['Percentuale'] = df['Percentuale'].round(4)
    df.to_csv('clean_data/clean_meud_h.csv', index=False)


if __name__ == "__main__":
    os.makedirs('clean_data', exist_ok=True)
    remove_old_files()

    print("Avvio della pulizia dei file geografici e delle partecipazioni.")

    clean_vanguard_c('data/vwce_c.csv', 'vwce')
    clean_vanguard_h('data/vwce_h.csv', 'vwce')

    clean_vanguard_c('data/vgek_c.csv', 'vgek')
    clean_vanguard_h('data/vgek_h.csv', 'vgek')

    clean_vanguard_c('data/vjpa_c.csv', 'vjpa')
    clean_vanguard_h('data/vjpa_h.csv', 'vjpa')

    clean_vanguard_c('data/vnra_c.csv', 'vnra')
    clean_vanguard_h('data/vnra_h.csv', 'vnra')

    clean_meud_c('data/meud_c.csv')
    clean_meud_h('data/meud_h.csv')

    clean_eimi_c('data/eimi.csv')
    clean_eimi_h('data/eimi.csv')

    print("Pulizia completata. I file sono pronti in 'clean_data/'.")
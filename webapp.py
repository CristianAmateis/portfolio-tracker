import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Portafoglio", page_icon="", layout="wide")

st.sidebar.title("Pesi Portafoglio")
st.sidebar.markdown("Modifica i pesi in tempo reale per vedere come cambia l'esposizione.")

peso_vwce = st.sidebar.number_input("vwce (%)", min_value=0.0, max_value=100.0, value=20.0, step=1.0)
peso_meud = st.sidebar.number_input("meud (%)", min_value=0.0, max_value=100.0, value=30.0, step=1.0)
peso_eimi = st.sidebar.number_input("eimi (%)", min_value=0.0, max_value=100.0, value=20.0, step=1.0)
peso_vgek = st.sidebar.number_input("vgek (%)", min_value=0.0, max_value=100.0, value=10.0, step=1.0)
peso_vjpa = st.sidebar.number_input("vjpa (%)", min_value=0.0, max_value=100.0, value=10.0, step=1.0)
peso_vnra = st.sidebar.number_input("vnra (%)", min_value=0.0, max_value=100.0, value=10.0, step=1.0)

pesi_etf = {
    'vwce': peso_vwce / 100,
    'meud': peso_meud / 100,
    'eimi': peso_eimi / 100,
    'vgek': peso_vgek / 100,
    'vjpa': peso_vjpa / 100,
    'vnra': peso_vnra / 100
}

totale_pesi = sum(pesi_etf.values()) * 100
if abs(totale_pesi - 100.0) > 0.01:
    st.sidebar.warning(f"Attenzione: il totale è {totale_pesi:.1f}%, non 100%.")
else:
    st.sidebar.success(f"Totale: {totale_pesi:.1f}%")


def calculate_exposure(pesi_dict, file_type):
    """
    Legge i file della cartella clean_data (file_type = '_c' o '_h'),
    applica i pesi della sidebar e restituisce un DataFrame unificato e ordinato.
    """
    dfs = []

    file_map = {
        'vwce': f'clean_data/clean_vwce{file_type}.csv',
        'meud': f'clean_data/clean_meud{file_type}.csv',
        'eimi': f'clean_data/clean_eimi{file_type}.csv',
        'vgek': f'clean_data/clean_vgek{file_type}.csv',
        'vjpa': f'clean_data/clean_vjpa{file_type}.csv',
        'vnra': f'clean_data/clean_vnra{file_type}.csv'
    }
    
    for ticker, peso in pesi_dict.items():
        if peso > 0:
            try:
                df = pd.read_csv(file_map[ticker])
                df['Percentuale'] = df['Percentuale'] * peso
                dfs.append(df)
            except FileNotFoundError:
                st.error(f"Errore: File {file_map[ticker]} non trovato. Hai lanciato csv_cleaner.py?")
                return None
            
    if not dfs:
        return None
        
    df_totale = pd.concat(dfs, ignore_index=True)

    if file_type == '_c':
        df_final = df_totale.groupby('Regione')['Percentuale'].sum().reset_index()
        df_final = df_final.sort_values(by='Percentuale', ascending=False)

    elif file_type == '_h':
        df_final = df_totale.groupby('Ticker').agg({'Nome': 'first', 'Percentuale': 'sum'}).reset_index()
        df_final = df_final.sort_values(by='Percentuale', ascending=False)
        
    df_final['Percentuale'] = df_final['Percentuale'].round(2)
    return df_final


df_geo = calculate_exposure(pesi_etf, '_c')
df_aziende = calculate_exposure(pesi_etf, '_h')


st.title("Dashboard Portafoglio")

if df_geo is not None and df_aziende is not None:
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Nazioni Esposte", f"{len(df_geo[df_geo['Percentuale'] > 0])}")
    col2.metric("Aziende Possedute", f"{len(df_aziende[df_aziende['Percentuale'] > 0])}")
    top_stock = df_aziende.iloc[0]
    col3.metric("Azienda Più Pesata", f"{top_stock['Nome']}", f"{top_stock['Percentuale']}%")
    
    st.divider()

    tab_geo, tab_holdings = st.tabs(["Esposizione Geografica", "Holding Aziendali"])
    
    with tab_geo:
        sub1, sub2, sub3 = st.tabs(["Grafico a Barre", "Treemap", "Tabella"])
        
        with sub1:
            fig_bar_geo = px.bar(
                df_geo, x='Percentuale', y='Regione', orientation='h',
                text='Percentuale', color='Percentuale', color_continuous_scale='Blues'
            )
            fig_bar_geo.update_layout(yaxis={'categoryorder': 'total ascending'}, height=800)
            fig_bar_geo.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
            st.plotly_chart(fig_bar_geo, use_container_width=True)
            
        with sub2:
            df_tree = df_geo[df_geo['Percentuale'] > 0]
            fig_tree_geo = px.treemap(
                df_tree, path=['Regione'], values='Percentuale',
                color='Percentuale', color_continuous_scale='Blues'
            )
            fig_tree_geo.update_traces(textinfo="label+value")
            fig_tree_geo.update_layout(height=600)
            st.plotly_chart(fig_tree_geo, use_container_width=True)
            
        with sub3:
            st.dataframe(df_geo.style.format({'Percentuale': '{:.2f}%'}), use_container_width=True)

    with tab_holdings:
        sub4, sub5 = st.tabs(["Top 50 (Grafico)", "Tabella Completa"])
        
        with sub4:
            st.markdown("Visualizzazione limitata alle **Top 50 aziende** per evitare il sovraccarico del grafico.")
            
            df_top50 = df_aziende.head(50).copy()
            # UNIAMO NOME E TICKER PER EVITARE PROBLEMI CON DOPPIE AZIONI (es. GOOG e GOOGL)
            df_top50['Etichetta'] = df_top50['Nome'] + " (" + df_top50['Ticker'].astype(str) + ")"
            
            fig_bar_stock = px.bar(
                df_top50, x='Percentuale', y='Etichetta', orientation='h',
                text='Percentuale', color='Percentuale', color_continuous_scale='Greens',
                hover_data=['Nome', 'Ticker']
            )
            fig_bar_stock.update_layout(yaxis={'categoryorder':'total ascending'}, height=1000)
            fig_bar_stock.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
            st.plotly_chart(fig_bar_stock, use_container_width=True)
            
        with sub5:
            st.markdown("Qui puoi esplorare e cercare tutte le azioni attualmente nel tuo portafoglio. Clicca sulle colonne per ordinarle o usa la lente d'ingrandimento in alto a destra per cercare.")
            st.dataframe(df_aziende.style.format({'Percentuale': '{:.2f}%'}), use_container_width=True)
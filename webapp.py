import streamlit as st
import pandas as pd
import plotly.express as px

# Impostazioni base della pagina
st.set_page_config(page_title="Dashboard Portafoglio", page_icon="🌍", layout="wide")

st.title("🌍 Esposizione Geografica del Portafoglio")
st.markdown("Questa dashboard interattiva mostra l'allocazione geografica totale dei tuoi investimenti, calcolata in base ai pesi degli ETF inseriti.")

# Funzione per caricare i dati (nascosta in cache per velocizzare i caricamenti)
@st.cache_data
def load_data():
    try:
        # Legge il file CSV generato dal tuo script precedente
        df = pd.read_csv("portafoglio_totale.csv")
        return df
    except FileNotFoundError:
        return None

df = load_data()

if df is not None:
    # Mostriamo un riepilogo rapido in alto
    top_country = df.iloc[0]
    total_countries = len(df[df['Percentuale'] > 0])
    
    col1, col2 = st.columns(2)
    col1.metric("Esposizione Principale", f"{top_country['Regione']}", f"{top_country['Percentuale']}%")
    col2.metric("Nazioni Totali nel Portafoglio", f"{total_countries}")
    
    st.divider()

    # Creiamo dei Tab per diverse modalità di visualizzazione
    tab1, tab2, tab3 = st.tabs(["📊 Grafico a Barre", "🗺️ Mappa ad Albero (Treemap)", "📋 Tabella Dati"])
    
    with tab1:
        st.subheader("Esposizione per Singolo Paese")
        
        # Grafico a barre interattivo con Plotly
        fig_bar = px.bar(
            df, 
            x='Percentuale', 
            y='Regione', 
            orientation='h',
            text='Percentuale',
            color='Percentuale',
            color_continuous_scale='Blues' # Scala di blu elegante
        )
        # Ordina dal più grande (in alto) al più piccolo (in basso) ed espande l'altezza
        fig_bar.update_layout(yaxis={'categoryorder':'total ascending'}, height=900)
        fig_bar.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
        
        # Mostra il grafico
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with tab2:
        st.subheader("Proporzioni del Portafoglio")
        st.markdown("Questo grafico (Treemap) mostra i pesi come blocchi proporzionali. Passa il mouse per i dettagli.")
        
        # Treemap interattivo
        df_tree = df[df['Percentuale'] > 0] # Rimuoviamo i valori a 0 per evitare errori
        fig_tree = px.treemap(
            df_tree, 
            path=['Regione'], 
            values='Percentuale',
            color='Percentuale',
            color_continuous_scale='Blues'
        )
        fig_tree.update_traces(textinfo="label+value")
        fig_tree.update_layout(height=600)
        
        st.plotly_chart(fig_tree, use_container_width=True)
        
    with tab3:
        st.subheader("Dati Dettagliati")
        # Mostra il dataframe con le percentuali formattate col simbolo %
        st.dataframe(
            df.style.format({'Percentuale': '{:.2f}%'}),
            use_container_width=True,
            height=600
        )
        
else:
    st.error("⚠️ File 'portafoglio_totale.csv' non trovato. Assicurati che si trovi nella stessa cartella di questo script.")
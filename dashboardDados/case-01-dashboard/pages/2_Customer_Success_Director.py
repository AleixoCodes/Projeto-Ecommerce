import streamlit as st
import plotly.express as px
import sys
import os
import pandas as pd

# Adicionar o diretório raiz do projeto ao Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import get_db_connection, fetch_data

st.set_page_config(
    page_title="Diretor de Customer Success",
    page_icon="👥",
    layout="wide",
)

st.title("Análise de Clientes")

# --- Conexão com o banco de dados e busca dos dados ---
conn = get_db_connection()

query_clientes = "SELECT * FROM public_gold_cs.clientes_segmentacao"
df_clientes = fetch_data(conn, query_clientes)

if conn and not df_clientes.empty:
    # --- KPIs ---
    total_clientes = df_clientes['cliente_id'].nunique()
    receita_total = df_clientes['receita_total'].sum()
    ticket_medio_geral = receita_total / df_clientes['total_compras'].sum() if df_clientes['total_compras'].sum() > 0 else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Clientes", f"{total_clientes:,}")
    col2.metric("Receita Total dos Clientes", f"R$ {receita_total:,.2f}")
    col3.metric("Ticket Médio Geral", f"R$ {ticket_medio_geral:,.2f}")

    st.markdown("---")

    # --- Gráficos ---
    col1, col2 = st.columns(2)

    # Distribuição de Clientes por Segmento
    df_segmento_count = df_clientes.groupby('segmento_cliente')['cliente_id'].count().reset_index()
    fig_segmento_pie = px.pie(df_segmento_count, names='segmento_cliente', values='cliente_id', title='Distribuição de Clientes por Segmento', hole=.3)
    col1.plotly_chart(fig_segmento_pie, use_container_width=True)

    # Receita por Segmento
    df_segmento_receita = df_clientes.groupby('segmento_cliente')['receita_total'].sum().reset_index()
    fig_segmento_bar = px.bar(df_segmento_receita, x='segmento_cliente', y='receita_total', title='Receita Total por Segmento', color='segmento_cliente', labels={'segmento_cliente': 'Segmento', 'receita_total': 'Receita Total (R$)'})
    col2.plotly_chart(fig_segmento_bar, use_container_width=True)

    st.markdown("---")

    # Top 10 Clientes por Receita
    st.subheader("Top 10 Clientes por Receita")
    df_top_10_clientes = df_clientes.nlargest(10, 'receita_total')[['nome_cliente', 'estado', 'segmento_cliente', 'receita_total', 'total_compras', 'ticket_medio']]
    st.dataframe(df_top_10_clientes.style.format({'receita_total': 'R${:,.2f}', 'ticket_medio': 'R${:,.2f}'}), use_container_width=True)

    st.markdown("---")
    
    # Receita por Estado (Mapa)
    st.subheader("Distribuição de Receita por Estado")
    df_receita_estado = df_clientes.groupby('estado')['receita_total'].sum().reset_index()
    
    # GeoJSON para os estados do Brasil
    geojson_url = "https://raw.githubusercontent.com/codeforamerica/click_that_hood/master/public/data/brazil-states.geojson"
    
    fig_mapa_receita = px.choropleth(
        df_receita_estado,
        geojson=geojson_url,
        featureidkey="properties.sigla",
        locations="estado",
        color="receita_total",
        color_continuous_scale="viridis",
        scope="south america",
        title="Receita por Estado",
        labels={'receita_total':'Receita Total (R$)', 'estado': 'Estado'}
    )
    fig_mapa_receita.update_geos(fitbounds="locations", visible=False)
    st.plotly_chart(fig_mapa_receita, use_container_width=True)


else:
    st.warning("Não foram encontrados dados de clientes ou a conexão com o banco de dados falhou.")

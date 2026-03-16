import streamlit as st
import plotly.express as px
import sys
import os
import pandas as pd

# Adicionar o diretório raiz do projeto ao Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import get_db_connection, fetch_data

st.set_page_config(
    page_title="Diretor Comercial",
    page_icon="💼",
    layout="wide",
)

st.title("Análise de Vendas")

# --- Conexão com o banco de dados e busca dos dados ---
conn = get_db_connection()

query_vendas = "SELECT * FROM public_gold_sales.vendas_temporais"
df_vendas = fetch_data(conn, query_vendas)


if conn and not df_vendas.empty:
    # --- KPIs ---
    total_receita = df_vendas['total_receita'].sum()
    quantidade_total = df_vendas['total_quantidade'].sum()
    total_vendas = df_vendas['total_vendas'].sum()
    # Nota: A contagem de clientes únicos é uma soma dos clientes únicos diários,
    # o que pode superestimar o número total de clientes únicos no período total.
    clientes_unicos_aprox = df_vendas['total_clientes'].sum()
    ticket_medio = total_receita / total_vendas if total_vendas > 0 else 0


    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Receita Total", f"R$ {total_receita:,.2f}")
    col2.metric("Quantidade Total", f"{quantidade_total:,}")
    col3.metric("Total de Vendas", f"{total_vendas:,}")
    col4.metric("Clientes Únicos (Aprox.)", f"{clientes_unicos_aprox:,}")
    col5.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")

    st.markdown("---")

    # --- Gráficos ---
    # Receita por mês
    df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])
    df_receita_mensal = df_vendas.groupby(df_vendas['data_venda'].dt.to_period('M'))['total_receita'].sum().reset_index()
    df_receita_mensal['data_venda'] = df_receita_mensal['data_venda'].dt.strftime('%Y-%m')
    fig_receita_mensal = px.line(df_receita_mensal, x='data_venda', y='total_receita', title='Receita Total por Mês', markers=True, labels={'data_venda': 'Mês', 'total_receita': 'Receita (R$)'})
    st.plotly_chart(fig_receita_mensal, use_container_width=True)


    col1, col2 = st.columns(2)

    # Horarios de pico
    df_horarios_pico = df_vendas.groupby('venda_hora')['total_receita'].sum().nlargest(5).reset_index()
    fig_horarios_pico = px.bar(df_horarios_pico, x='venda_hora', y='total_receita', title='Top 5 Horários de Pico de Vendas', color='venda_hora', labels={'venda_hora': 'Hora do Dia', 'total_receita': 'Receita (R$)'})
    col1.plotly_chart(fig_horarios_pico, use_container_width=True)

    # Dias da semana
    df_dias_semana = df_vendas.copy()
    df_dias_semana['tipo_dia'] = df_dias_semana['venda_dia_semana'].apply(lambda x: 'Fim de Semana' if x in ['Sábado', 'Domingo'] else 'Dia Útil')
    df_receita_tipo_dia = df_dias_semana.groupby('tipo_dia')['total_receita'].sum().reset_index()
    fig_dias_semana = px.pie(df_receita_tipo_dia, values='total_receita', names='tipo_dia', title='Receita por Tipo de Dia (Dia Útil vs. Fim de Semana)')
    col2.plotly_chart(fig_dias_semana, use_container_width=True)

else:
    st.warning("Não foram encontrados dados de vendas ou a conexão com o banco de dados falhou.")

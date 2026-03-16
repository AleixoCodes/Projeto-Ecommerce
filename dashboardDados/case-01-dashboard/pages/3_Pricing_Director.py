import streamlit as st
import plotly.express as px
import sys
import os
import pandas as pd

# Adicionar o diretório raiz do projeto ao Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import get_db_connection, fetch_data

st.set_page_config(
    page_title="Diretor de Pricing",
    page_icon="💰",
    layout="wide",
)

st.title("Análise de Preços e Competitividade")

# --- Conexão com o banco de dados e busca dos dados ---
conn = get_db_connection()

query_precos = "SELECT * FROM public_gold_pricing.precos_competitividade"
df_precos = fetch_data(conn, query_precos)

if conn and not df_precos.empty:
    # --- KPIs ---
    total_produtos = df_precos['produto_id'].nunique()
    produtos_abaixo_media = df_precos[df_precos['classificacao_preco'].isin(['ABAIXO_DA_MEDIA', 'MAIS_BARATO_QUE_TODOS'])]['produto_id'].nunique()
    produtos_acima_media = df_precos[df_precos['classificacao_preco'].isin(['ACIMA_DA_MEDIA', 'MAIS_CARO_QUE_TODOS'])]['produto_id'].nunique()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Produtos Analisados", f"{total_produtos:,}")
    col2.metric("Produtos com Preço Abaixo da Média", f"{produtos_abaixo_media:,}")
    col3.metric("Produtos com Preço Acima da Média", f"{produtos_acima_media:,}")

    st.markdown("---")

    # --- Gráficos ---
    # Distribuição de Produtos por Classificação de Preço
    st.subheader("Distribuição de Produtos por Classificação de Preço")
    df_classificacao = df_precos.groupby('classificacao_preco')['produto_id'].count().reset_index().rename(columns={'produto_id': 'total_produtos'})
    fig_classificacao = px.bar(df_classificacao, x='classificacao_preco', y='total_produtos', title='Nº de Produtos por Classificação de Preço', color='classificacao_preco', labels={'classificacao_preco': 'Classificação', 'total_produtos': 'Total de Produtos'})
    st.plotly_chart(fig_classificacao, use_container_width=True)

    st.markdown("---")

    col1, col2 = st.columns([3, 2])

    # Top 10 Produtos Mais Caros vs Concorrência
    with col1:
        st.subheader("Top 10 Produtos Mais Caros vs. Média da Concorrência")
        df_top_10_caros = df_precos.nlargest(10, 'diferenca_percentual_vs_media')[['nome_produto', 'categoria', 'marca', 'nosso_preco', 'preco_medio_concorrentes', 'diferenca_percentual_vs_media']]
        st.dataframe(df_top_10_caros.style.format({
            'nosso_preco': 'R${:,.2f}',
            'preco_medio_concorrentes': 'R${:,.2f}',
            'diferenca_percentual_vs_media': '{:.2f}%'
        }), use_container_width=True)

    # Competitividade por Categoria
    with col2:
        st.subheader("Competitividade por Categoria")
        df_categoria_diff = df_precos.groupby('categoria')['diferenca_percentual_vs_media'].mean().reset_index()
        fig_categoria = px.bar(df_categoria_diff, y='categoria', x='diferenca_percentual_vs_media', orientation='h', title='Diferença Média de Preço por Categoria', labels={'categoria': 'Categoria', 'diferenca_percentual_vs_media': 'Diferença Média (%)'})
        fig_categoria.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_categoria, use_container_width=True)
        
    st.markdown("---")

    st.subheader("Análise de Correlação: Preço vs. Desempenho de Vendas")
    scatter_fig = px.scatter(df_precos, x='diferenca_percentual_vs_media', y='quantidade_total', 
                            color='classificacao_preco',
                            hover_data=['nome_produto'],
                            title="Relação entre Competitividade de Preço e Quantidade Vendida",
                            labels={'diferenca_percentual_vs_media': 'Diferença % vs. Média Concorrência', 'quantidade_total': 'Quantidade Total Vendida'})
    st.plotly_chart(scatter_fig, use_container_width=True)


else:
    st.warning("Não foram encontrados dados de preços ou a conexão com o banco de dados falhou.")

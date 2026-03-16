import streamlit as st
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

st.set_page_config(
    page_title="Dashboard de Análise de Dados",
    page_icon="📊",
    layout="wide",
)

# --- Conteúdo da Página Principal ---
st.title("📊 Dashboard de Análise de Dados E-commerce")

st.markdown("""
    Bem-vindo ao Dashboard de Análise de Dados.
    Este painel fornece insights sobre as principais áreas de negócio da empresa,
    permitindo uma análise detalhada da performance de Vendas, Clientes e Preços.
    
    **Utilize o menu na barra lateral para navegar entre as diferentes visões:**
    
    - **Análise de Vendas:** Monitore as métricas de vendas, como receita, volume e tendências temporais.
    - **Análise de Clientes:** Explore a segmentação da base de clientes e identifique os clientes mais valiosos.
    - **Análise de Preços:** Compare a competitividade dos seus preços em relação ao mercado.
    
    *Os dados são atualizados diariamente e refletem a posição do dia anterior.*
""")

st.sidebar.image("https://www.creativefabrica.com/wp-content/uploads/2022/06/17/Ecommerce-Logo-Design-Graphics-32523051-1.jpg", width=True)
st.sidebar.success("Selecione uma das visões acima para começar.")

st.info("Projeto de dashboard desenvolvido com Streamlit, conectado a um banco de dados PostgreSQL no Supabase, com modelagem de dados feita com dbt, seguindo uma arquitetura medallion.")

import psycopg2
import pandas as pd
import os
import streamlit as st

# Carregar as variáveis de ambiente
from dotenv import load_dotenv
load_dotenv()

@st.cache_resource
def get_db_connection():
    """Estabelece conexão com o banco de dados PostgreSQL."""
    try:
        conn = psycopg2.connect(
            host=os.getenv("SUPABASE_HOST"),
            port=os.getenv("SUPABASE_PORT"),
            database=os.getenv("SUPABASE_DB"),
            user=os.getenv("SUPABASE_USER"),
            password=os.getenv("SUPABASE_PASSWORD")
        )
        return conn
    except psycopg2.OperationalError as e:
        st.error(f"Erro ao conectar ao banco de dados: {e}")
        return None

@st.cache_data
def fetch_data(_conn, query: str):
    """
    Busca dados do banco de dados usando a consulta fornecida
    e os retorna como um DataFrame do pandas.
    """
    if _conn:
        try:
            df = pd.read_sql(query, _conn)
            return df
        except Exception as e:
            st.error(f"Erro ao buscar dados: {e}")
            return pd.DataFrame()
    return pd.DataFrame()

# 📊 Plataforma de Análise de Dados para E-commerce

Este projeto demonstra a construção de uma plataforma completa de análise de dados para um cenário de e-commerce, desde a transformação dos dados brutos até a visualização em um dashboard interativo.

## Visão Geral

A solução é composta por duas partes principais:

1.  **ETL com dbt (Data Build Tool):** Um projeto dbt robusto que se conecta a uma base de dados PostgreSQL (como Supabase, AWS RDS, etc.), e aplica transformações nos dados brutos seguindo uma arquitetura medalhão (`Bronze` -> `Silver` -> `Gold`). Isso garante que os dados sejam limpos, estruturados e prontos para análise.
2.  **Dashboard com Streamlit:** Uma aplicação interativa que consome os dados da camada `Gold` e os apresenta em diferentes painéis, cada um focado em uma área de negócio (Vendas, Sucesso do Cliente, Precificação), permitindo que diretores e analistas tomem decisões baseadas em dados.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.11+
- **Transformação de Dados:** dbt (Data Build Tool)
- **Dashboard Interativo:** Streamlit
- **Banco de Dados:** PostgreSQL
- **Gerenciamento de Dependências:** `pip` e `requirements.txt`
- **Gerenciamento de Ambiente:** `venv` e `.env`

---

## 📂 Estrutura do Projeto

O repositório está organizado em duas pastas principais:

- `imersaoDados/ecommerce/`: Contém todo o projeto dbt, incluindo os modelos SQL para as camadas `bronze`, `silver` e `gold`.
- `dashboardDados/case-01-dashboard/`: Contém a aplicação Streamlit, com a página principal (`app.py`) e as páginas de cada diretoria.

---

## 🚀 Como Executar o Projeto

Siga os passos abaixo para configurar e executar a plataforma completa em sua máquina local.

### Pré-requisitos

- **Git:** Para clonar o repositório.
- **Python 3.11 ou superior:** Para executar o dbt e o Streamlit.

### 1. Clone o Repositório

```bash
git clone <https://github.com/AleixoCodes/Projeto-Ecommerce>
cd <NOME_DA_PASTA_DO_PROJETO>
```

### 2. Configuração do dbt (Transformação de Dados)

Esta etapa irá configurar o ambiente para transformar os dados brutos no seu banco de dados.

**a. Navegue até a pasta do projeto dbt e crie um ambiente virtual:**

```bash
cd imersaoDados/ecommerce
python -m venv .venv
```

**b. Ative o ambiente virtual:**

- **No Windows:**
  ```bash
  .venv\Scripts\activate
  ```
- **No macOS/Linux:**
  ```bash
  source .venv/bin/activate
  ```

**c. Instale as dependências do dbt:**

```bash
pip install dbt-postgres
```

**d. Configure seu perfil de conexão (`profiles.yml`):**

O dbt precisa saber como se conectar ao seu banco de dados. Crie uma pasta `.dbt` no seu diretório de usuário (ex: `C:\Users\SeuUsuario\.dbt\` no Windows ou `~/.dbt/` no Linux/Mac) e, dentro dela, crie um arquivo chamado `profiles.yml` com o seguinte conteúdo, substituindo os placeholders pelos seus dados:

```yaml
ecommerce:
  target: dev
  outputs:
    dev:
      type: postgres
      host: <SEU_HOST_DO_BANCO>
      user: <SEU_USUARIO_DO_BANCO>
      password: <SUA_SENHA_DO_BANCO>
      port: <SUA_PORTA>
      dbname: <NOME_DO_BANCO>
      schema: <SEU_SCHEMA_PRINCIPAL> # ex: public
      threads: 4
```

**e. Execute o dbt para aplicar as transformações:**

```bash
dbt run
```

Ao final, você terá as tabelas e views das camadas `bronze`, `silver` e `gold` criadas no seu banco de dados.

### 3. Configuração do Dashboard (Visualização)

Agora, com os dados transformados, vamos iniciar o dashboard.

**a. Navegue até a pasta do projeto Streamlit e crie um ambiente virtual:**

Abra um **novo terminal**, navegue de volta para a raiz do projeto e entre na pasta do dashboard:

```bash
cd ../../dashboardDados/case-01-dashboard
python -m venv .venv
```

**b. Ative o ambiente virtual:**

- **No Windows:**
  ```bash
  .venv\Scripts\activate
  ```
- **No macOS/Linux:**
  ```bash
  source .venv/bin/activate
  ```

**c. Instale as dependências do Streamlit:**

```bash
pip install -r requirements.txt
```

**d. Crie um arquivo de variáveis de ambiente (`.env`):**

Na mesma pasta (`case-01-dashboard`), crie um arquivo chamado `.env` e preencha com a string de conexão do seu banco de dados, seguindo o formato:

```
DATABASE_URL="postgresql://<USUARIO>:<SENHA>@<HOST>:<PORTA>/<NOME_DO_BANCO>"
```
*Substitua os placeholders pelas suas credenciais.*

**e. Execute a aplicação Streamlit:**

```bash
streamlit run app.py
```

Pronto! Uma aba abrirá no seu navegador com o dashboard interativo em execução.

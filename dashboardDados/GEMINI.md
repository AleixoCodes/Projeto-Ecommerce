# GEMINI.md

## Project Overview

This project is a data analysis and visualization dashboard built with Python. It uses Streamlit to create an interactive web interface for exploring data from a PostgreSQL database hosted on Supabase.

The project follows a medallion architecture (Bronze -> Silver -> Gold) for data processing, with the final data marts being used for the dashboard. The data is related to an e-commerce business, with data marts for sales, customer segmentation, and price competitiveness.

The dashboard is designed to be used by three different directors (Commercial, Customer Success, and Pricing), with each having their own dedicated page with relevant KPIs and charts.

## Key Technologies

*   **Database:** PostgreSQL (Supabase)
*   **Data Modeling:** dbt
*   **Dashboard:** Streamlit
*   **Data Access:** psycopg2-binary, pandas
*   **Charting:** Plotly

## Data Marts

The dashboard is powered by three data marts in the Gold layer:

*   `public_gold_sales.vendas_temporais`: Aggregated sales metrics by time dimensions.
*   `public_gold_cs.clientes_segmentacao`: Customer segmentation based on revenue (simplified RFM).
*   `public_gold_pricing.precos_competitividade`: Price competitiveness analysis against competitors.

For detailed information about the data marts, refer to the `.lim/database.md` file.

## Building and Running

To run this project, you will need Python 3.10+ and the dependencies listed in `case-01-dashboard/requirements.txt`.

1.  **Set up the environment:**

    *   Create a `.env` file in the `case-01-dashboard` directory with the following content, replacing the placeholders with your actual Supabase credentials:

        ```
        SUPABASE_HOST=your-host.supabase.co
        SUPABASE_PORT=5432
        SUPABASE_DB=postgres
        SUPABASE_USER=your-user
        SUPABASE_PASSWORD=your-password
        ```
    *   Alternatively, you can use the `POSTGRES_URL` from the root `.env` file to construct the individual environment variables.

2.  **Install dependencies:**

    ```bash
    cd case-01-dashboard
    pip install -r requirements.txt
    ```

3.  **Run the Streamlit app:**

    ```bash
    streamlit run app.py
    ```

The dashboard should now be accessible at `http://localhost:8501`.

## Development Conventions

*   **Data-Driven:** The dashboard is entirely driven by the data in the Gold layer data marts. Any changes to the data structure or business logic should be done in the dbt models and reflected in the `database.md` file.
*   **Modular Design:** The Streamlit app is organized into separate pages for each director, making it easy to maintain and extend.
*   **Interactive Charts:** The dashboard uses Plotly to create interactive charts, allowing users to explore the data in more detail.
*   **Clear and Concise:** The dashboard is designed to be self-service, with clear and concise KPIs and charts that are easy to understand.
*   **Environment Variables:** All database credentials and other sensitive information are stored in a `.env` file and loaded into the application using `python-dotenv`.

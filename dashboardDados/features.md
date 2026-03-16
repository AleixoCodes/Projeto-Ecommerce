# Dashboard Features

This document outlines the features to be implemented in the data analysis and visualization dashboard.

## 1. Project Setup

*   [ ] Create the main application file (`app.py`).
*   [ ] Set up the basic Streamlit page structure with a title and sidebar.
*   [ ] Load environment variables for database connection.

## 2. Database Connection

*   [ ] Create a module to handle the connection to the PostgreSQL database on Supabase.
*   [ ] Implement a function to fetch data from the database using `psycopg2` and `pandas`.

## 3. Dashboard Pages

*   [ ] Create a multi-page structure using Streamlit's session state or a similar mechanism.
*   [ ] Create three separate pages:
    *   Commercial Director
    *   Customer Success Director
    *   Pricing Director

## 4. Commercial Director Page

*   [ ] Fetch data from the `public_gold_sales.vendas_temporais` data mart.
*   [ ] Display key performance indicators (KPIs) for sales.
*   [ ] Create interactive charts (e.g., time series analysis) using Plotly.

## 5. Customer Success Director Page

*   [ ] Fetch data from the `public_gold_cs.clientes_segmentacao` data mart.
*   [ ] Display KPIs for customer segmentation.
*   [ ] Create charts to visualize customer segments (e.g., bar chart of customers per segment).

## 6. Pricing Director Page

*   [ ] Fetch data from the `public_gold_pricing.precos_competitividade` data mart.
*   [ ] Display KPIs for price competitiveness.
*   [ ] Create charts to compare prices with competitors.

## 7. Styling and Final Touches

*   [ ] Apply custom styling to improve the look and feel of the dashboard.
*   [ ] Add descriptive text and explanations for the charts and KPIs.
*   [ ] Ensure the dashboard is user-friendly and intuitive.

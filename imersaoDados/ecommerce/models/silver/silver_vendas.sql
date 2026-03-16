SELECT
    v.id_venda,
    v.data_venda,
    v.id_cliente,
    v.id_produto,
    v.canal_venda,
    v.quantidade,
    v.preco_unitario::NUMERIC(10,2) AS preco_unitario,
    -- coluna calculada
    v.quantidade * v.preco_unitario AS receita_venda,
    -- dimensões temporais
    DATE(v.data_venda::timestamp) AS data_de_venda,
    EXTRACT(YEAR FROM v.data_venda::timestamp) AS venda_ano,
    EXTRACT(MONTH FROM v.data_venda::timestamp) AS venda_mes,
    EXTRACT(DAY FROM v.data_venda::timestamp) AS venda_dia,
    EXTRACT(DOW FROM v.data_venda::timestamp) AS venda_dia_semana, -- 0: domingo, 1: segunda, ..., 6: sábado
    EXTRACT(HOUR FROM v.data_venda::timestamp) AS venda_hora

FROM {{ ref('bronze_vendas') }} v
SELECT 
    v.data_de_venda AS data_venda,
    v.venda_ano,
    v.venda_mes,
    v.venda_dia,
    CASE
        v.venda_dia_semana
        WHEN 0 THEN 'Domingo'
        WHEN 1 THEN 'Segunda'
        WHEN 2 THEN 'Terça'
        WHEN 3 THEN 'Quarta'
        WHEN 4 THEN 'Quinta'
        WHEN 5 THEN 'Sexta'
        WHEN 6 THEN 'Sábado'
    END AS venda_dia_semana,
    v.venda_hora,
    SUM(v.quantidade) AS total_quantidade,
    SUM(v.receita_venda) AS total_receita,
    COUNT(DISTINCT v.id_venda) AS total_vendas,
    COUNT(DISTINCT v.id_cliente) AS total_clientes,
    AVG(v.preco_unitario)::NUMERIC(10,2) AS preco_medio_unitario

FROM {{ ref('silver_vendas') }} v
GROUP BY 1, 2, 3, 4, 5, 6
ORDER BY data_venda DESC, v.venda_hora
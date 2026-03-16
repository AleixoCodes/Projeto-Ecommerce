-- Modelo: vendas_mes_a_mes_ytd.sql
-- Descrição: Agregação mês-a-mês com YTD acumulado e taxas de crescimento M/M e YTD
-- Fonte: {{ ref('silver_vendas') }}

with vendas_mes as (
    select
        venda_ano,
        venda_mes,
        concat(venda_ano, '-', lpad(cast(venda_mes as varchar), 2, '0')) as ano_mes,
        sum(receita_venda) as receita_mensal,
        sum(quantidade) as quantidade_mes
    from {{ ref('silver_vendas') }}
    group by 1, 2
),

ytd as (
    select
        venda_ano,
        venda_mes,
        ano_mes,
        receita_mensal,
        quantidade_mes,
        sum(receita_mensal) over (partition by venda_ano order by venda_mes rows between unbounded preceding and current row) as receita_ytd,
        sum(quantidade_mes) over (partition by venda_ano order by venda_mes rows between unbounded preceding and current row) as quantidade_ytd
    from vendas_mes
),

final as (
    select
        venda_ano,
        venda_mes,
        ano_mes,
        receita_mensal,
        quantidade_mes,
        receita_ytd,
        quantidade_ytd,
        lag(receita_mensal) over (partition by venda_ano order by venda_mes) as receita_mes_prev,
        receita_mensal - lag(receita_mensal) over (partition by venda_ano order by venda_mes) as receita_mm,
        case
            when lag(receita_mensal) over (partition by venda_ano order by venda_mes) is null then null
            when lag(receita_mensal) over (partition by venda_ano order by venda_mes) = 0 then null
            else CAST( (CAST(receita_mensal AS NUMERIC) / lag(receita_mensal) over (partition by venda_ano order by venda_mes) - 1) * 100 AS DECIMAL(10,2))
        end as receita_mm_pct,
        lag(receita_ytd) over (partition by venda_ano order by venda_mes) as receita_ytd_prev,
        case
            when lag(receita_ytd) over (partition by venda_ano order by venda_mes) is null then null
            when lag(receita_ytd) over (partition by venda_ano order by venda_mes) = 0 then null
            else CAST( (CAST(receita_ytd AS NUMERIC) / lag(receita_ytd) over (partition by venda_ano order by venda_mes) - 1) * 100 AS DECIMAL(10,2))
        end as receita_ytd_growth_pct
    from ytd
)

select
    venda_ano,
    venda_mes,
    ano_mes,
    receita_mensal,
    quantidade_mes,
    receita_ytd,
    quantidade_ytd,
    receita_mes_prev,
    receita_mm,
    receita_mm_pct,
    receita_ytd_prev,
    receita_ytd_growth_pct
from final
order by venda_ano, venda_mes
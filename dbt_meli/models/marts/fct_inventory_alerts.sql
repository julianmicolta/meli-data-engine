{{ config(schema='marts', materialized='table') }}

WITH products AS (
    SELECT 
        *
    FROM {{ ref('stg_products') }}
),

sales_agg AS (
    SELECT 
        product_id,
        SUM(quantity) as total_sold_7d
    FROM {{ ref('stg_sales') }}
    GROUP BY 1
)

SELECT 
    p.product_id,
    p.product_name,
    p.current_stock,
    COALESCE(s.total_sold_7d, 0) as total_sold_7d,
    CASE 
        WHEN p.current_stock < s.total_sold_7d THEN 'CRITICAL'
        WHEN p.current_stock < (s.total_sold_7d * 1.5) THEN 'LOW STOCK'
        ELSE 'OPTIMAL'
    END as inventory_status
FROM products p
LEFT JOIN sales_agg s ON p.product_id = s.product_id
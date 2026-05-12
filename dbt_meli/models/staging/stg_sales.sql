{{ config(schema='staging', materialized='view') }}

SELECT 
    order_id::int as order_id,
    product_id::int as product_id,
    quantity::int as quantity,
    order_date::timestamp as sold_at
FROM {{ source('raw_data', 'sales') }}
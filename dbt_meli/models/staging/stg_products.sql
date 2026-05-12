{{ config(schema='staging', materialized='view') }}

SELECT 
    product_id::int as product_id,
    product_name::varchar as product_name,
    current_stock::int as current_stock,
    category::varchar as category
FROM {{ source('raw_data', 'products') }}
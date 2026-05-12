-- Si esta consulta devuelve algo, el test falla.
SELECT
    product_id,
    current_stock
FROM {{ ref('stg_products') }}
WHERE current_stock < 0
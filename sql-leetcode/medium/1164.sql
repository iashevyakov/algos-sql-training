-- https://leetcode.com/problems/product-price-at-a-given-date/


WITH products_prices_before AS (
    SELECT
    product_id,
    new_price,
    ROW_NUMBER() OVER (PARTITION BY product_id ORDER BY change_date DESC) as row_num
    FROM Products
    WHERE change_date <= '2019-08-16'
),
distinct_products AS (
    SELECT DISTINCT(product_id)
    FROM Products
)

SELECT dp.product_id, COALESCE(ppb.new_price, 10) as price
FROM distinct_products dp
LEFT JOIN products_prices_before ppb
ON dp.product_id = ppb.product_id AND ppb.row_num = 1
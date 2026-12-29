-- https://leetcode.com/problems/restaurant-growth

WITH date_amount AS (
    SELECT visited_on, SUM(amount) as amount
    FROM Customer
    GROUP BY visited_on
),
moving_metrics AS (
    SELECT
        visited_on,
        SUM(amount) OVER (
            ORDER BY visited_on
            RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
        ) AS amount,
        ROUND(
            SUM(amount) OVER (
                ORDER BY visited_on
                RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
            ) / 7.0,
            2
        ) AS average_amount
    FROM date_amount
)

SELECT *
FROM moving_metrics
WHERE visited_on >= (SELECT MIN(visited_on) FROM date_amount) + INTERVAL '6 days'
ORDER BY visited_on;
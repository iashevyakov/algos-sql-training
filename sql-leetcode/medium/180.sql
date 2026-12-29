-- https://leetcode.com/problems/consecutive-numbers/

WITH rows_with_diff AS (
    SELECT
        num,
        LEAD(id, 1) OVER (PARTITION BY num ORDER BY id) - id as diff1,
        LEAD(id, 2) OVER (PARTITION BY num ORDER BY id) - id as diff2
    FROM Logs
)

SELECT
    DISTINCT(num) as ConsecutiveNums
FROM rows_with_diff
WHERE diff1 = 1 AND diff2 = 2
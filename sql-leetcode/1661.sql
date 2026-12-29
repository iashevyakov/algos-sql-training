-- https://leetcode.com/problems/average-time-of-process-per-machine/description

WITH processes AS (
    SELECT machine_id, process_id, MAX(timestamp) - MIN(timestamp) as process_time
    FROM Activity
    GROUP by machine_id, process_id
)

SELECT machine_id, ROUND(AVG(process_time)::numeric, 3) as processing_time
FROM processes
GROUP BY machine_id;


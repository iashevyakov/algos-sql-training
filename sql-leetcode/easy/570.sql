-- https://leetcode.com/problems/managers-with-at-least-5-direct-reports


WITH frm AS (
    SELECT managerId
    FROM Employee
    WHERE managerId IS NOT NULL
    GROUP BY managerId
    HAVING COUNT(*) >=5
)

SELECT name
FROM Employee
JOIN frm ON Employee.id = frm.managerId;
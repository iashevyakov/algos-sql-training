-- https://leetcode.com/problems/nth-highest-salary/

CREATE OR REPLACE FUNCTION NthHighestSalary(N INT) RETURNS TABLE (Salary INT) AS $$
BEGIN
  RETURN QUERY (
    -- Write your PostgreSQL query statement below.
    WITH ranked_salaries AS (
        SELECT
            e.salary,
            DENSE_RANK() OVER (ORDER BY e.salary DESC) as row_rank
        FROM Employee e
    )

    SELECT MAX(rs.salary)
    FROM ranked_salaries rs
    WHERE row_rank = N
  );
END;
$$ LANGUAGE plpgsql;
-- https://leetcode.com/problems/rank-scores/

SELECT
    s.score,
    DENSE_RANK() OVER (ORDER BY s.score DESC) as rank
FROM Scores s
ORDER BY s.score DESC
SELECT company, COUNT(*) as total
FROM users
GROUP BY company
ORDER BY total DESC;
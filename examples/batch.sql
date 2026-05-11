-- Example slow queries for batch optimization
-- Usage: queryforge analyze examples/batch.sql --top 10

SELECT * FROM orders WHERE user_id IN (SELECT id FROM users WHERE country = 'US');
SELECT o.*, u.name FROM orders o JOIN users u ON o.user_id = u.id ORDER BY o.created_at DESC;
SELECT COUNT(*) FROM products p LEFT JOIN categories c ON p.category_id = c.id WHERE c.name = 'Electronics';
SELECT * FROM inventory WHERE quantity < 10 OR warehouse_id = 5;
SELECT DISTINCT country FROM users WHERE created_at > '2025-01-01' ORDER BY country;

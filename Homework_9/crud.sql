SELECT id, name, email FROM users;

SELECT title, price
FROM products
WHERE price > 30
ORDER BY price DESC;

UPDATE orders
SET status = 'paid'
WHERE id = 2;

DELETE FROM orders
WHERE status = 'cancelled';

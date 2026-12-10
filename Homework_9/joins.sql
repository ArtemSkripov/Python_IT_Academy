SELECT 
    users.name,
    orders.id,
    products.title,
    order_items.quantity,
    products.price * order_items.quantity
FROM orders
JOIN users ON orders.user_id = users.id
JOIN order_items ON orders.id = order_items.order_id
JOIN products ON order_items.product_id = products.id;

SELECT 
    users.name,
    COUNT(orders.id),
    SUM(products.price * order_items.quantity)
FROM users
LEFT JOIN orders ON users.id = orders.user_id
LEFT JOIN order_items ON orders.id = order_items.order_id
LEFT JOIN products ON order_items.product_id = products.id
GROUP BY users.id, users.name
ORDER BY SUM(products.price * order_items.quantity) DESC;

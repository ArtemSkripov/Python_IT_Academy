INSERT INTO users (name, email) VALUES
('Анна', 'anna@mail.ru'),
('Иван', 'ivan@mail.ru'),
('Олег', 'oleg@mail.ru');

INSERT INTO products (title, price) VALUES
('Клавиатура', 50.0),
('Мышь', 25.0),
('Монитор', 300.0);

INSERT INTO orders (user_id, status) VALUES
(1, 'paid'),
(1, 'new'),
(2, 'cancelled');

INSERT INTO order_items (order_id, product_id, quantity) VALUES
(1, 1, 1),
(1, 2, 2),
(2, 3, 1),
(3, 2, 1);

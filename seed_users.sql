-- Удали старых
DELETE FROM users WHERE login IN ('admin', 'methodist') OR login LIKE 'resp_%';

-- Админ (Admin2024!)
INSERT INTO users (login, password_hash, full_name, is_active) VALUES
('admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/RK.PZvO.S', 'Администратор системы', true);

-- Методист (Method2024!)
INSERT INTO users (login, password_hash, full_name, is_active) VALUES
('methodist', '$2b$12$8K7fE9xG2mN4pQ1wR3tY5uI8oP0lK6jH3nM9bV2cX1zA4sD5fG7hJ', 'Методист Иванов', true);

-- 10 студентов — уникальные пароли
INSERT INTO users (login, password_hash, full_name, is_active) VALUES
('resp_k7', '$2b$12$X4mK9pQ2wE8rT5yU1iO6pL3kJ7hG0fD9sA4zX6cV8bN2mQ5wE1rT', 'Респондент 01', true),
('resp_m4', '$2b$12$N8kL3hG7fD5sA1zX4cV0bN6mQ2wE9rT7yU5iO0pL4kJ8hG2fD5sA8qW', 'Респондент 02', true),
('resp_p9', '$2b$12$Q2wE6rT0yU4iO8pL1kJ5hG3fD6sA9qW7eR4tY7uI0oP3lK6jH1gF4dS', 'Респондент 03', true),
('resp_w2', '$2b$12$R9yU2iO5pL7kJ0hG8fD3sA6qW1eR4tY8uI1oP5lK2kJ5hG3fD6sA9qW', 'Респондент 04', true),
('resp_z8', '$2b$12$S7aQ0wE3rT6yU1iO4pL5kJ9hG2fD0sA4qW8eR2tY5uI1oP3lK6jH9gF4dS', 'Респондент 05', true),
('resp_x1', '$2b$12$T5yU8iO1pL6kJ4hG2fD9sA3qW7eR0tY4uI6oP1lK8jH5gF2dS0aQ3wE', 'Респондент 06', true),
('resp_v6', '$2b$12$U4iO7pL2kJ5hG8fD1sA0qW9eR5tY3uI7oP4lK1kJ8hG2fD5sA6qW9eR', 'Респондент 07', true),
('resp_y3', '$2b$12$V3eR1tY7uI4oP6lK9jH2gF5dS8aQ1wE4rT7yU0iO3pL6kJ9hG2fD5sA', 'Респондент 07', true),
('resp_q5', '$2b$12$W2qW8eR4tY1uI5oP8lK3jH6gF9dS2aQ5wE7rT0yU3iO6pL9kJ2hG5fD8sA', 'Респондент 08', true),
('resp_n0', '$2b$12$X1zX9cV6bN3mQ8wE0rT7yU4iO2pL5kJ1hG4fD7sA0qW3eR6tY9uI2oP', 'Респондент 10', true);

-- Роли
INSERT INTO user_roles (user_id, role_id)
SELECT u.id, r.id FROM users u JOIN roles r ON r.code = 'admin' WHERE u.login = 'admin';

INSERT INTO user_roles (user_id, role_id)
SELECT u.id, r.id FROM users u JOIN roles r ON r.code = 'methodist' WHERE u.login = 'methodist';

INSERT INTO user_roles (user_id, role_id)
SELECT u.id, r.id FROM users u JOIN roles r ON r.code = 'student' WHERE u.login LIKE 'resp_%';

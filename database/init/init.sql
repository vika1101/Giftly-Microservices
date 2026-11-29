CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INTEGER,
    interests TEXT
);

CREATE TABLE IF NOT EXISTS gifts (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    category VARCHAR(100),
    price NUMERIC(10, 2),
    description TEXT
);

INSERT INTO gifts (name, category, price, description)
VALUES
    ('Книга', 'Освіта', 450, 'Цікава книга для читання'),
    ('Навушники', 'Техніка', 1200, 'Бездротові навушники'),
    ('Настільна гра', 'Розваги', 650, 'Гра для компанії'),
    ('Плед', 'Дім', 550, 'М’який теплий плед'),
    ('Набір косметики', 'Краса', 800, 'Подарунковий набір')
ON CONFLICT DO NOTHING;
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS clients;

CREATE TABLE clients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    product TEXT NOT NULL,
    amount DECIMAL,
    client_id INTEGER NOT NULL,
    FOREIGN KEY (client_id) REFERENCES clients(id)
);

INSERT INTO clients (name, email) VALUES ('Ana', 'ana@gmail.com');
INSERT INTO clients (name, email) VALUES ('Carlos', 'carlosmartinez@gmail.com');
INSERT INTO clients (name, email) VALUES ('Ramon', 'ramon@gmail.com');

INSERT INTO orders (product, amount, client_id) VALUES ('Raton', 125.4, 1);
INSERT INTO orders (product, amount, client_id) VALUES ('HDMI', 14.5, 2);
INSERT INTO orders (product, amount, client_id) VALUES ('Pantalla', 142.5, 2);
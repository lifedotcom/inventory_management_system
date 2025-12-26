CREATE DATABASE inventory_management;
USE inventory_management;

CREATE TABLE products (
    id VARCHAR(100) PRIMARY KEY,
    name VARCHAR(100),
    quantity INT,
    price FLOAT
);

CREATE TABLE sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id VARCHAR(100),
    quantity_sold INT,
    sale_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id)
);


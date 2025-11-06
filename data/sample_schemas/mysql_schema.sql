-- MySQL Sample Schema: Sales & Orders Data
-- Database: demo_db

CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    shipping_country VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS order_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    discount_percent DECIMAL(5, 2) DEFAULT 0.00,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
);

CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price DECIMAL(10, 2) NOT NULL,
    stock_quantity INT DEFAULT 0,
    supplier VARCHAR(100)
);

-- Sample Data
INSERT INTO orders (customer_id, order_date, total_amount, status, shipping_country) VALUES
(1, '2023-10-15', 1250.00, 'completed', 'USA'),
(2, '2023-09-20', 450.00, 'completed', 'USA'),
(3, '2023-11-01', 890.00, 'completed', 'France'),
(4, '2023-08-10', 320.00, 'completed', 'Spain'),
(5, '2023-10-25', 1500.00, 'completed', 'Japan'),
(6, '2023-09-15', 670.00, 'completed', 'UAE'),
(7, '2023-10-05', 540.00, 'completed', 'Canada'),
(8, '2023-11-02', 2100.00, 'completed', 'Germany'),
(9, '2023-07-30', 280.00, 'completed', 'China'),
(10, '2023-10-20', 950.00, 'completed', 'UK'),
(1, '2023-11-03', 780.00, 'pending', 'USA'),
(3, '2023-11-04', 1200.00, 'processing', 'France');

INSERT INTO order_items (order_id, product_name, category, quantity, unit_price, discount_percent) VALUES
(1, 'Laptop Pro 15', 'Electronics', 1, 1200.00, 0.00),
(1, 'Wireless Mouse', 'Accessories', 1, 50.00, 0.00),
(2, 'Office Chair', 'Furniture', 1, 450.00, 0.00),
(3, 'Standing Desk', 'Furniture', 1, 890.00, 10.00),
(4, 'Keyboard Mechanical', 'Accessories', 2, 160.00, 0.00),
(5, 'Monitor 27inch', 'Electronics', 2, 750.00, 0.00),
(6, 'Webcam HD', 'Electronics', 1, 120.00, 0.00),
(6, 'Headphones', 'Accessories', 2, 275.00, 0.00),
(7, 'Desk Lamp', 'Furniture', 3, 180.00, 0.00),
(8, 'Laptop Pro 15', 'Electronics', 1, 1200.00, 0.00),
(8, 'Monitor 27inch', 'Electronics', 1, 750.00, 0.00),
(8, 'Docking Station', 'Accessories', 1, 150.00, 0.00),
(9, 'USB Hub', 'Accessories', 2, 140.00, 0.00),
(10, 'Office Chair', 'Furniture', 2, 475.00, 0.00);

INSERT INTO products (product_name, category, price, stock_quantity, supplier) VALUES
('Laptop Pro 15', 'Electronics', 1200.00, 45, 'TechSupply Co'),
('Monitor 27inch', 'Electronics', 750.00, 78, 'TechSupply Co'),
('Wireless Mouse', 'Accessories', 50.00, 200, 'AccessoriesPlus'),
('Keyboard Mechanical', 'Accessories', 160.00, 120, 'AccessoriesPlus'),
('Office Chair', 'Furniture', 450.00, 35, 'OfficeFurniture Ltd'),
('Standing Desk', 'Furniture', 890.00, 22, 'OfficeFurniture Ltd'),
('Webcam HD', 'Electronics', 120.00, 95, 'TechSupply Co'),
('Headphones', 'Accessories', 275.00, 150, 'AudioGear Inc'),
('Desk Lamp', 'Furniture', 60.00, 180, 'OfficeFurniture Ltd'),
('Docking Station', 'Accessories', 150.00, 65, 'TechSupply Co');

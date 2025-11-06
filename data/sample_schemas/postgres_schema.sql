-- PostgreSQL Sample Schema: Customer Data
-- Database: demo_db

CREATE TABLE IF NOT EXISTS customers (
    customer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    region VARCHAR(50),
    country VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS customer_segments (
    segment_id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    segment_type VARCHAR(50), -- 'premium', 'standard', 'basic'
    lifetime_value DECIMAL(10, 2),
    last_purchase_date DATE
);

-- Sample Data
INSERT INTO customers (first_name, last_name, email, phone, region, country) VALUES
('John', 'Doe', 'john.doe@email.com', '+1-555-0101', 'North America', 'USA'),
('Jane', 'Smith', 'jane.smith@email.com', '+1-555-0102', 'North America', 'USA'),
('Pierre', 'Dubois', 'pierre.dubois@email.com', '+33-1-5555-0103', 'Europe', 'France'),
('Maria', 'Garcia', 'maria.garcia@email.com', '+34-91-555-0104', 'Europe', 'Spain'),
('Yuki', 'Tanaka', 'yuki.tanaka@email.com', '+81-3-5555-0105', 'Asia', 'Japan'),
('Ahmed', 'Hassan', 'ahmed.hassan@email.com', '+971-4-555-0106', 'Middle East', 'UAE'),
('Sarah', 'Johnson', 'sarah.johnson@email.com', '+1-555-0107', 'North America', 'Canada'),
('Hans', 'Mueller', 'hans.mueller@email.com', '+49-30-555-0108', 'Europe', 'Germany'),
('Li', 'Wei', 'li.wei@email.com', '+86-10-5555-0109', 'Asia', 'China'),
('Emma', 'Brown', 'emma.brown@email.com', '+44-20-5555-0110', 'Europe', 'UK');

INSERT INTO customer_segments (customer_id, segment_type, lifetime_value, last_purchase_date) VALUES
(1, 'premium', 15000.00, '2023-10-15'),
(2, 'standard', 5000.00, '2023-09-20'),
(3, 'premium', 12000.00, '2023-11-01'),
(4, 'basic', 1500.00, '2023-08-10'),
(5, 'premium', 18000.00, '2023-10-25'),
(6, 'standard', 6000.00, '2023-09-15'),
(7, 'standard', 4500.00, '2023-10-05'),
(8, 'premium', 20000.00, '2023-11-02'),
(9, 'basic', 2000.00, '2023-07-30'),
(10, 'standard', 7000.00, '2023-10-20');

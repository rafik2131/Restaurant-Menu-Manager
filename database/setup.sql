-- Restaurant Menu Manager Database Setup
-- Run this script to create the required database and table

-- Create database (run as superuser)
-- CREATE DATABASE restaurant_db;

-- Connect to the restaurant_db database and run the following:

-- Create menu_items table
CREATE TABLE IF NOT EXISTS menu_items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample data (optional)
INSERT INTO menu_items (name, price) VALUES 
    ('Margherita Pizza', 12.99),
    ('Caesar Salad', 8.99),
    ('Chicken Burger', 11.99),
    ('Pasta Carbonara', 14.99),
    ('Chocolate Cake', 6.99)
ON CONFLICT DO NOTHING;

-- Create an index on name for faster searches
CREATE INDEX IF NOT EXISTS idx_menu_items_name ON menu_items(name);

-- Grant permissions (adjust username as needed)
-- GRANT ALL PRIVILEGES ON TABLE menu_items TO your_username;
-- GRANT USAGE, SELECT ON SEQUENCE menu_items_id_seq TO your_username;


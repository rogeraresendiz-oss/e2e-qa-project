-- Run this in MySQL Workbench (or via CLI) to create the database, table and seed data.
CREATE DATABASE IF NOT EXISTS qa_app;
USE qa_app;

CREATE TABLE IF NOT EXISTS users (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    username   VARCHAR(50)  NOT NULL UNIQUE,
    email      VARCHAR(100) NOT NULL,
    password   VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Seed user used by the login tests (plain-text password: demo app only!)
INSERT INTO users (username, email, password)
VALUES ('admin', 'admin@example.com', 'Admin123')
ON DUPLICATE KEY UPDATE username = username;

-- Dedicated DB user for the app and tests (run as root in Workbench)
CREATE USER IF NOT EXISTS 'qa_user'@'localhost' IDENTIFIED BY 'qa_pass';
CREATE USER IF NOT EXISTS 'qa_user'@'127.0.0.1' IDENTIFIED BY 'qa_pass';
GRANT ALL PRIVILEGES ON qa_app.* TO 'qa_user'@'localhost';
GRANT ALL PRIVILEGES ON qa_app.* TO 'qa_user'@'127.0.0.1';
FLUSH PRIVILEGES;

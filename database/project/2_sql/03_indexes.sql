USE showroom_meuble;

CREATE INDEX idx_products_name ON products(ProductName);

CREATE INDEX idx_products_price ON products(Price);

CREATE INDEX idx_customers_name ON customers(FullName);

CREATE INDEX idx_inquiries_status_date ON inquiries(Status, CreatedAt);

CREATE INDEX idx_logs_table_date ON audit_logs(TableName, LoggedAt);

SHOW INDEX FROM products;

EXPLAIN SELECT ProductID, ProductName, Price
FROM products
WHERE ProductName LIKE 'Sofa%';

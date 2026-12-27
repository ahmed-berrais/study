USE showroom_meuble;

ALTER TABLE products CHANGE ProductLabel ProductName VARCHAR(100) NOT NULL;

ALTER TABLE products ADD IsActive TINYINT NOT NULL DEFAULT 1;

ALTER TABLE products ADD CONSTRAINT CHCK_product_active CHECK (IsActive IN (0,1));

ALTER TABLE products ADD Barcode VARCHAR(20);

ALTER TABLE products DROP COLUMN Barcode;

ALTER TABLE customers MODIFY COLUMN FullName VARCHAR(100) NOT NULL;

ALTER TABLE customers ALTER COLUMN City DROP DEFAULT;

ALTER TABLE customers ALTER COLUMN City SET DEFAULT 'Sousse';

ALTER TABLE showrooms ADD OpeningDate DATE;

ALTER TABLE inquiries ADD UserID INT;

ALTER TABLE inquiries ADD FOREIGN KEY (UserID) REFERENCES users(UserID) ON DELETE SET NULL;

ALTER TABLE logs RENAME audit_logs;

ALTER TABLE audit_logs ADD DbUser VARCHAR(100);

DESCRIBE products;
DESCRIBE customers;
DESCRIBE showrooms;
DESCRIBE inquiries;
DESCRIBE audit_logs;

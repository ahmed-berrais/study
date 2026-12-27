# The SQL scripts explained

Run them in the order of the numbers. A foreign key needs its parent table first, so the order matters.

## 01_create_tables.sql

- `DROP DATABASE IF EXISTS` then `CREATE DATABASE`: we always start clean. **All the data is deleted.**
- `CHARACTER SET utf8mb4`: accepts accents and Arabic letters.
- **Order of the tables:** parents first (roles, showrooms, categories...), then children (users, products...), then the junction tables.
- `INT AUTO_INCREMENT PRIMARY KEY`: MySQL gives 1, 2, 3... alone. We do not write the ID in the INSERT.
- `CONSTRAINT CHCK_price CHECK (...)`: we give a name to the rule. In the labs, two rules named CHCK gave the error 3822 (duplicate name), so each one has its own name. The app also uses this name to show a clear message.
- `Email LIKE '%_@_%._%'`: at least one character, `@`, one character, a dot, one character.
- `DEFAULT CURRENT_TIMESTAMP`: the date is written alone. `ON UPDATE CURRENT_TIMESTAMP` in inventory: the date changes alone at each update.

| Constraint | Type in the course |
|---|---|
| PRIMARY KEY, UNIQUE | Key constraint |
| NOT NULL, CHECK, DEFAULT, data type | Domain constraint |
| FOREIGN KEY | Referential integrity constraint |

## 02_alter_tables.sql

```sql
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
```

| Command | What it does here |
|---|---|
| CHANGE | Renames ProductLabel to ProductName |
| ADD (column) | IsActive, OpeningDate, UserID, DbUser |
| ADD CONSTRAINT | IsActive accepts only 0 or 1 |
| ADD then DROP COLUMN | Barcode is added, then removed: SKU is enough |
| MODIFY | FullName was VARCHAR(50) and could be NULL. Now VARCHAR(100) NOT NULL |
| DROP DEFAULT, SET DEFAULT | The default city goes from Tunis to Sousse |
| ADD FOREIGN KEY | Links inquiries to the employee who answers |
| RENAME | logs becomes audit_logs |

**CHANGE or MODIFY?** CHANGE can rename the column. MODIFY only changes the type or the rules.

## 03_indexes.sql

An index is like the index of a book: MySQL goes directly to the page and does not read all the book.

- MySQL already makes one for each PRIMARY KEY, UNIQUE and FOREIGN KEY. We add those for searching and sorting.
- `idx_inquiries_status_date (Status, CreatedAt)` has two columns: it helps for the new inquiries sorted by date.
- `EXPLAIN` shows how MySQL works. `type = range` and `key = idx_products_name` mean that the index is used.
- `LIKE 'Sofa%'` uses the index. `LIKE '%Sofa%'` does not, because the start is unknown.
- *Why not an index everywhere?* Each INSERT and UPDATE must also update the indexes, so writing becomes slower.

## 04_insert_data.sql

- Same order: parents before children.
- Several rows in one INSERT, separated by commas.
- `DEFAULT` for Nabil Hamdi: the city is Sousse.
- Some data is there on purpose: Rugs has no product, Olivier has no product, two customers have no inquiry, two products have no collection, Nabeul has no stock. Without them, LEFT, RIGHT and FULL JOIN would show nothing special.
- Users have a hash, not a password.

## 05, 06 and 11

See `03_queries_explained.md`.

## 07_views.sql

A view is a **virtual table**: a saved SELECT. It has no data. When the tables change, the view changes too. Three advantages from the course: simple access, manipulating data, security.

### ProductCatalog

```sql
CREATE VIEW ProductCatalog AS
SELECT p.ProductID, p.SKU, p.ProductName, p.Description, p.Price, c.CategoryName, l.CollectionName, r.RoomName,
s.Material, s.Color, s.WidthCm, s.DepthCm, s.HeightCm,
COALESCE((SELECT SUM(i.Quantity) FROM inventory AS i WHERE i.ProductID = p.ProductID), 0) AS TotalStock
FROM products AS p
INNER JOIN categories AS c ON p.CategoryID = c.CategoryID
INNER JOIN room_types AS r ON p.RoomTypeID = r.RoomTypeID
LEFT JOIN collections AS l ON p.CollectionID = l.CollectionID
LEFT JOIN product_specifications AS s ON p.ProductID = s.ProductID
WHERE p.IsActive = 1;
```

Everything for the public catalog. INNER JOIN for category and room (always present), LEFT JOIN for the collection (can be NULL). The subquery calculates the total stock, and COALESCE changes NULL to 0. `IsActive = 1` hides the old products.

### AvailableProducts

```sql
CREATE VIEW AvailableProducts AS
SELECT p.SKU, p.ProductName, p.Price, s.ShowroomName, s.City, i.Quantity
FROM products AS p
INNER JOIN inventory AS i ON p.ProductID = i.ProductID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
WHERE p.IsActive = 1 AND i.Quantity > 0;
```

Where we can find each product now (quantity more than 0).

### LowStockItems

```sql
CREATE VIEW LowStockItems AS
SELECT p.ProductID, p.SKU, p.ProductName, s.ShowroomName, i.Quantity, i.MinQuantity
FROM inventory AS i
INNER JOIN products AS p ON i.ProductID = p.ProductID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
WHERE i.Quantity <= i.MinQuantity;
```

The quantity is at the minimum or below: to order.

### CustomerInquirySummary

```sql
CREATE VIEW CustomerInquirySummary AS
SELECT c.CustomerID, c.FullName, c.City, COUNT(i.InquiryID) AS TotalInquiries,
COUNT(IF(i.InquiryType = 'Quote', 1, NULL)) AS Quotes,
COUNT(IF(i.InquiryType = 'Visit', 1, NULL)) AS Visits,
MAX(i.CreatedAt) AS LastInquiry
FROM customers AS c LEFT JOIN inquiries AS i ON c.CustomerID = i.CustomerID
GROUP BY c.CustomerID, c.FullName, c.City;
```

One line per customer. `COUNT(IF(type = 'Quote', 1, NULL))` counts only the quotes, because COUNT ignores NULL. LEFT JOIN keeps the customers with 0 request.

### InquiryDetails

```sql
CREATE VIEW InquiryDetails AS
SELECT i.InquiryID, i.InquiryType, i.Status, i.Message, i.VisitDate, i.CreatedAt,
c.CustomerID, c.FullName AS Customer, c.Phone, s.ShowroomID, s.ShowroomName,
i.UserID, COALESCE(u.FullName, 'Not assigned') AS Employee
FROM inquiries AS i
INNER JOIN customers AS c ON i.CustomerID = c.CustomerID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
LEFT JOIN users AS u ON i.UserID = u.UserID;
```

Joins 4 tables so the app writes a short query.

### StockValue

```sql
CREATE VIEW StockValue AS
SELECT s.ShowroomName, SUM(i.Quantity) AS TotalUnits, SUM(i.Quantity * p.Price) AS TotalValue
FROM showrooms AS s
INNER JOIN inventory AS i ON s.ShowroomID = i.ShowroomID
INNER JOIN products AS p ON i.ProductID = p.ProductID
GROUP BY s.ShowroomName;
```

Units and value (quantity x price) of each showroom.

### UsersPublic: security

```sql
CREATE VIEW UsersPublic AS
SELECT u.UserID, u.FullName, u.Email, r.RoleName, s.ShowroomName, u.IsActive
FROM users AS u
INNER JOIN roles AS r ON u.RoleID = r.RoleID
LEFT JOIN showrooms AS s ON u.ShowroomID = s.ShowroomID;
```

The users **without PasswordHash**. Staff can read this view but not the table users.

### Update, rename and drop a view (Lab 13)

```sql
CREATE VIEW PriceView AS
SELECT ProductID, SKU, Price FROM products;

UPDATE PriceView SET Price = 430.000 WHERE ProductID = 5;

SELECT ProductID, ProductName, Price FROM products WHERE ProductID = 5;

UPDATE PriceView SET Price = 420.000 WHERE ProductID = 5;

RENAME TABLE PriceView TO ProductPriceView;

DROP VIEW ProductPriceView;
```

- The UPDATE on the view changes the **real** table products. Then we put the price back.
- It works because PriceView reads one table with no GROUP BY. We cannot update CustomerInquirySummary.
- RENAME TABLE also works for a view. DROP VIEW deletes the view, not the data.

## 08_procedures.sql

A procedure is SQL code saved in the server, started with CALL.

**Words to know**

| Word | Meaning |
|---|---|
| DELIMITER // | The body contains many `;`. We change the end sign, so MySQL does not stop at the first one. We go back to `;` at the end |
| BEGIN ... END | Start and end of the body |
| DECLARE | Creates a variable |
| SET | Gives a value to a variable |
| LAST_INSERT_ID() | The last AUTO_INCREMENT number of our session |
| SIGNAL SQLSTATE '45000' | We create our own error (number 1644) |
| EXIT HANDLER FOR SQLEXCEPTION | If any error happens: do this and leave |
| ROLLBACK, RESIGNAL | Cancel everything, then send the error to the caller |
| FOR UPDATE | Locks the row: two employees cannot take the last chair at the same time |

### GetProductsDetails and GetProductsInPriceRange

```sql
CREATE PROCEDURE GetProductsDetails()
SELECT * FROM ProductCatalog;

CREATE PROCEDURE GetProductsInPriceRange(MinimumValue DECIMAL(10,3), MaximumValue DECIMAL(10,3))
SELECT * FROM ProductCatalog WHERE Price BETWEEN MinimumValue AND MaximumValue ORDER BY Price;
```

Same as Lab 15: one without parameter, one with a minimum and a maximum. One statement, so no BEGIN and no DELIMITER.

### AddProduct

```sql
CREATE PROCEDURE AddProduct(
    inputSKU CHAR(8),
    inputName VARCHAR(100),
    inputDescription TEXT,
    inputPrice DECIMAL(10,3),
    inputCategoryID INT,
    inputCollectionID INT,
    inputRoomTypeID INT,
    inputMaterial VARCHAR(50),
    inputColor VARCHAR(30),
    inputWidth INT,
    inputDepth INT,
    inputHeight INT,
    inputShowroomID INT,
    inputQuantity INT
)
BEGIN
    DECLARE newProductID INT;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    INSERT INTO products (SKU, ProductName, Description, Price, CategoryID, CollectionID, RoomTypeID)
    VALUES (inputSKU, inputName, inputDescription, inputPrice, inputCategoryID, inputCollectionID, inputRoomTypeID);

    SET newProductID = LAST_INSERT_ID();

    INSERT INTO product_specifications (ProductID, Material, Color, WidthCm, DepthCm, HeightCm)
    VALUES (newProductID, inputMaterial, inputColor, inputWidth, inputDepth, inputHeight);

    INSERT INTO inventory (ProductID, ShowroomID, Quantity)
    VALUES (newProductID, inputShowroomID, inputQuantity);

    COMMIT;

    SELECT newProductID AS ProductID;
END //
```

A new product needs 3 INSERT: products, product_specifications, inventory.
1. Insert the product.
2. Keep its new ID in `newProductID`.
3. Use this ID in the two other tables.
4. COMMIT.

If the width is 0, the second INSERT is refused by the CHECK, the handler does ROLLBACK, and the product is not saved either. **All or nothing.** The test proves it.

### UpdateStock

```sql
CREATE PROCEDURE UpdateStock(inputProductID INT, inputShowroomID INT, inputChange INT)
BEGIN
    DECLARE currentQuantity INT DEFAULT NULL;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    SET currentQuantity = (SELECT Quantity FROM inventory
    WHERE ProductID = inputProductID AND ShowroomID = inputShowroomID FOR UPDATE);

    IF COALESCE(currentQuantity, 0) + inputChange < 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Not enough stock for this operation';
    END IF;

    IF currentQuantity IS NULL THEN
        INSERT INTO inventory (ProductID, ShowroomID, Quantity)
        VALUES (inputProductID, inputShowroomID, inputChange);
    ELSE
        UPDATE inventory SET Quantity = Quantity + inputChange
        WHERE ProductID = inputProductID AND ShowroomID = inputShowroomID;
    END IF;

    COMMIT;

    SELECT * FROM inventory WHERE ProductID = inputProductID AND ShowroomID = inputShowroomID;
END //
```

`inputChange` = +5 to add, -2 to remove.
1. Read the quantity and lock the row.
2. If the result is below 0: error.
3. If there is no line for this product in this showroom: INSERT. If not: UPDATE.

### TransferStock

```sql
CREATE PROCEDURE TransferStock(inputProductID INT, fromShowroomID INT, toShowroomID INT, inputQuantity INT)
BEGIN
    DECLARE availableQuantity INT DEFAULT NULL;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    IF inputQuantity <= 0 OR fromShowroomID = toShowroomID THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Choose two different showrooms and a positive quantity';
    END IF;

    START TRANSACTION;

    SET availableQuantity = (SELECT Quantity FROM inventory
    WHERE ProductID = inputProductID AND ShowroomID = fromShowroomID FOR UPDATE);

    IF COALESCE(availableQuantity, 0) < inputQuantity THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Not enough stock in the first showroom';
    END IF;

    UPDATE inventory SET Quantity = Quantity - inputQuantity
    WHERE ProductID = inputProductID AND ShowroomID = fromShowroomID;

    IF EXISTS (SELECT ProductID FROM inventory WHERE ProductID = inputProductID AND ShowroomID = toShowroomID) THEN
        UPDATE inventory SET Quantity = Quantity + inputQuantity
        WHERE ProductID = inputProductID AND ShowroomID = toShowroomID;
    ELSE
        INSERT INTO inventory (ProductID, ShowroomID, Quantity)
        VALUES (inputProductID, toShowroomID, inputQuantity);
    END IF;

    COMMIT;
END //
```

Two updates in one transaction: remove from one showroom, add to the other. The best example of why we need transactions.

### RegisterInquiry

```sql
CREATE PROCEDURE RegisterInquiry(
    inputCustomerID INT,
    inputShowroomID INT,
    inputType VARCHAR(20),
    inputMessage VARCHAR(500),
    inputVisitDate DATE,
    inputProductID INT,
    inputQuantity INT
)
BEGIN
    DECLARE newInquiryID INT;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    INSERT INTO inquiries (InquiryType, Message, VisitDate, CustomerID, ShowroomID)
    VALUES (inputType, inputMessage, inputVisitDate, inputCustomerID, inputShowroomID);

    SET newInquiryID = LAST_INSERT_ID();

    IF inputProductID IS NOT NULL THEN
        INSERT INTO inquiry_items (InquiryID, ProductID, Quantity, QuotedPrice)
        SELECT newInquiryID, ProductID, inputQuantity, IF(inputType = 'Quote', Price, NULL)
        FROM products WHERE ProductID = inputProductID;
    END IF;

    COMMIT;

    SELECT newInquiryID AS InquiryID;
END //
```

Used by the staff. Saves the request, then the product. For a quote, it copies the price of the day with `INSERT ... SELECT`.

### SubmitRequest

```sql
CREATE PROCEDURE SubmitRequest(
    inputFullName VARCHAR(100),
    inputEmail VARCHAR(100),
    inputPhone VARCHAR(20),
    inputCity VARCHAR(50),
    inputShowroomID INT,
    inputType VARCHAR(20),
    inputMessage VARCHAR(500),
    inputVisitDate DATE,
    inputProductID INT,
    inputQuantity INT
)
BEGIN
    DECLARE foundCustomerID INT DEFAULT NULL;
    DECLARE newInquiryID INT;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    SET foundCustomerID = (SELECT CustomerID FROM customers WHERE Email = inputEmail);

    IF foundCustomerID IS NULL THEN
        INSERT INTO customers (FullName, Email, Phone, City)
        VALUES (inputFullName, inputEmail, inputPhone, inputCity);
        SET foundCustomerID = LAST_INSERT_ID();
    END IF;

    INSERT INTO inquiries (InquiryType, Message, VisitDate, CustomerID, ShowroomID)
    VALUES (inputType, inputMessage, inputVisitDate, foundCustomerID, inputShowroomID);

    SET newInquiryID = LAST_INSERT_ID();

    IF inputProductID IS NOT NULL THEN
        INSERT INTO inquiry_items (InquiryID, ProductID, Quantity, QuotedPrice)
        SELECT newInquiryID, ProductID, inputQuantity, IF(inputType = 'Quote', Price, NULL)
        FROM products WHERE ProductID = inputProductID;
    END IF;

    COMMIT;

    SELECT newInquiryID AS InquiryID;
END //
```

Used by the public page. It searches the email first. If the customer does not exist, it creates the customer. Then it saves the request.
**Security:** the customer account has no right on the table customers. It can only call this procedure, and the procedure works with the rights of its creator (root). So a visitor can send a request but can never read the other customers.

## 09_triggers.sql

A trigger is code that starts **alone** when a table changes. Nobody calls it. Our 10 triggers:

| Table | AFTER INSERT | AFTER UPDATE | AFTER DELETE | BEFORE INSERT |
|---|---|---|---|---|
| products | yes | yes | yes | |
| inventory | yes | yes | yes | |
| inquiries | yes | yes | yes | yes (date) |

```sql
CREATE TRIGGER inventory_after_update AFTER UPDATE ON inventory
FOR EACH ROW
BEGIN
    IF OLD.Quantity <> NEW.Quantity THEN
        INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
        VALUES ('inventory', 'UPDATE', NEW.ProductID, CONCAT('Showroom ', NEW.ShowroomID, ' quantity ', OLD.Quantity, ' -> ', NEW.Quantity), @app_user_id, USER());
    END IF;
END //
```

- `FOR EACH ROW`: one time per changed row.
- `OLD` = the row before, `NEW` = the row after. INSERT has only NEW. DELETE has only OLD. UPDATE has both.
- `<>` : we write only if the quantity really changed.
- `@app_user_id`: a session variable. Python puts the ID of the connected employee in it. From the terminal, it is NULL.
- `USER()`: the MySQL account.

```sql
CREATE TRIGGER inquiries_before_insert BEFORE INSERT ON inquiries
FOR EACH ROW
BEGIN
    IF NEW.VisitDate < CURRENT_DATE THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'The visit date cannot be in the past';
    END IF;
END //
```

**BEFORE** because we want to stop the INSERT. *Why not a CHECK?* CHECK does not accept CURRENT_DATE, because its result changes every day.

**Why triggers and not Python for the logs?** With triggers, a change made in the terminal is also written.

## 10_users_roles.sql

- `CREATE ROLE`: a group of permissions. `CREATE USER`: an account with a password.
- `GRANT` gives a permission, `REVOKE` takes it back.
- `SET DEFAULT ROLE ALL`: the role is active at the connection. Without it, the user has the role but it is not active, and everything is refused.
- `@'localhost'`: the account works only from this computer.

| Account | Role | Can do |
|---|---|---|
| sm_admin | showroom_admin | Everything on this database |
| sm_staff | showroom_staff | CRUD on products, stock, customers, inquiries. Add and edit categories, collections, rooms, but not delete (REVOKE). Read showrooms. No access to users or audit_logs |
| sm_customer | showroom_customer | Read the catalog, the available products and the showrooms, call SubmitRequest |
| sm_login | none | Read users and roles, only for the login page |

**Do not mix them:** the table `roles` is for the people of the app. The MySQL roles are for the accounts of the server. Python makes the link: Admin uses sm_admin, Staff uses sm_staff.

**Least privilege:** each account has only what it needs.

## 12_backup.sh and 13_restore.sh

- `mysqldump` writes a file with all the CREATE and INSERT.
- `--routines --triggers`: also the procedures and the triggers.
- `--single-transaction`: a coherent copy while people are working.
- The restore reads this file. We can give another name to test without touching the real database: `./13_restore.sh backups/file.sql showroom_test`
- We tested it: the restored database had exactly the same data (CHECKSUM TABLE), 7 views, 7 procedures and 10 triggers.
- The accounts and the roles are not in the backup. On a new server, run `10_users_roles.sql` after the restore.

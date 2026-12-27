# Test results

MySQL 8.0.46-0ubuntu0.24.04.6 - 88 / 88 tests passed


## CRUD

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 1 | staff | Create a product | ('Test Sofa',) | ('Test Sofa',) | PASS |
| 2 | staff | Update a product | (1,) | (1,) | PASS |
| 3 | staff | Delete a product | (0,) | (0,) | PASS |
| 4 | staff | Create a category | (1,) | (1,) | PASS |
| 5 | staff | Update a collection | (2025,) | (2025,) | PASS |
| 6 | admin | Delete a category without products | (0,) | (0,) | PASS |
| 7 | staff | Create a stock line | (4,) | (4,) | PASS |
| 8 | staff | Update a stock line | (9,) | (9,) | PASS |
| 9 | staff | Delete a stock line | (0,) | (0,) | PASS |
| 10 | staff | Create a customer | ('Test Client',) | ('Test Client',) | PASS |
| 11 | staff | Update a customer | ('Tunis',) | ('Tunis',) | PASS |
| 12 | staff | Delete a customer | (0,) | (0,) | PASS |
| 13 | staff | Create an inquiry | ('New',) | ('New',) | PASS |
| 14 | staff | Update an inquiry | ('Closed',) | ('Closed',) | PASS |
| 15 | staff | Delete an inquiry | (0,) | (0,) | PASS |
| 16 | admin | Create a showroom | ('Gabes',) | ('Gabes',) | PASS |
| 17 | admin | Update a showroom | ('Bizerte',) | ('Bizerte',) | PASS |
| 18 | admin | Delete a showroom | (0,) | (0,) | PASS |
| 19 | admin | Create a user | (1,) | (1,) | PASS |
| 20 | admin | Update a user | (1,) | (1,) | PASS |
| 21 | admin | Delete a user | (0,) | (0,) | PASS |

## Constraints

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 22 | admin | NOT NULL: product without name | error 1048 | 1048 Column 'ProductName' cannot be null | PASS |
| 23 | admin | UNIQUE: SKU used twice | error 1062 | 1062 Duplicate entry 'SOF-0001' for key 'products.SKU' | PASS |
| 24 | admin | CHECK: SKU with 3 characters | error 3819 | 3819 Check constraint 'CHCK_sku' is violated. | PASS |
| 25 | admin | CHECK: negative price | error 3819 | 3819 Check constraint 'CHCK_price' is violated. | PASS |
| 26 | admin | Domain: price is a text | error 1366 | 1366 Incorrect decimal value: 'cheap' for column 'Price' at row 1 | PASS |
| 27 | admin | FOREIGN KEY: category does not exist | error 1452 | 1452 Cannot add or update a child row: a foreign key constraint fails (`showroom_meuble`.`products`, CONSTRAINT `products_ibfk_1` FOREIGN KEY (`CategoryID`) REFERENCES `categories` (`CategoryID`)) | PASS |
| 28 | admin | FOREIGN KEY: delete a category with products | error 1451 | 1451 Cannot delete or update a parent row: a foreign key constraint fails (`showroom_meuble`.`products`, CONSTRAINT `products_ibfk_1` FOREIGN KEY (`CategoryID`) REFERENCES `categories` (`CategoryID`)) | PASS |
| 29 | admin | FOREIGN KEY: delete a customer with inquiries | error 1451 | 1451 Cannot delete or update a parent row: a foreign key constraint fails (`showroom_meuble`.`inquiries`, CONSTRAINT `inquiries_ibfk_1` FOREIGN KEY (`CustomerID`) REFERENCES `customers` (`CustomerID`)) | PASS |
| 30 | admin | FOREIGN KEY: delete a requested product | error 1451 | 1451 Cannot delete or update a parent row: a foreign key constraint fails (`showroom_meuble`.`inquiry_items`, CONSTRAINT `inquiry_items_ibfk_2` FOREIGN KEY (`ProductID`) REFERENCES `products` (`ProductID`)) | PASS |
| 31 | admin | CHECK: negative stock | error 3819 | 3819 Check constraint 'CHCK_quantity' is violated. | PASS |
| 32 | admin | PRIMARY KEY: same product and showroom twice | error 1062 | 1062 Duplicate entry '1-1' for key 'inventory.PRIMARY' | PASS |
| 33 | admin | UNIQUE: second specification for a product (1:1) | error 1062 | 1062 Duplicate entry '1' for key 'product_specifications.ProductID' | PASS |
| 34 | admin | UNIQUE: customer email used twice | error 1062 | 1062 Duplicate entry 'sami.gharbi@email.com' for key 'customers.Email' | PASS |
| 35 | admin | CHECK: phone with 5 digits | error 3819 | 3819 Check constraint 'CHCK_customer_phone' is violated. | PASS |
| 36 | admin | CHECK: email without @ | error 3819 | 3819 Check constraint 'CHCK_customer_email' is violated. | PASS |
| 37 | admin | CHECK: unknown status | error 3819 | 3819 Check constraint 'CHCK_status' is violated. | PASS |
| 38 | admin | CHECK: quantity 0 in an inquiry | error 3819 | 3819 Check constraint 'CHCK_item_quantity' is violated. | PASS |
| 39 | admin | DEFAULT: customer without city | ('Sousse',) | ('Sousse',) | PASS |
| 40 | admin | CASCADE: delete a product also deletes its stock | (0,) | (0,) | PASS |
| 41 | admin | SET NULL: delete a user keeps the inquiries | (None,) | (None,) | PASS |

## Triggers

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 42 | admin | Price change is written with the old and new price | ('SOF-0001 price 1890.000 -> 999.000, active 1 -> 1',) | ('SOF-0001 price 1890.000 -> 999.000, active 1 -> 1',) | PASS |

## Views

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 43 | admin | SELECT on ProductCatalog | at least 1 row | 15 rows | PASS |
| 44 | admin | SELECT on AvailableProducts | at least 1 row | 26 rows | PASS |
| 45 | admin | SELECT on LowStockItems | at least 1 row | 9 rows | PASS |
| 46 | admin | SELECT on CustomerInquirySummary | at least 1 row | 10 rows | PASS |
| 47 | admin | SELECT on InquiryDetails | at least 1 row | 11 rows | PASS |
| 48 | admin | SELECT on StockValue | at least 1 row | 4 rows | PASS |
| 49 | admin | SELECT on UsersPublic | at least 1 row | 5 rows | PASS |
| 50 | admin | LowStockItems gives the same number as the table | 9 | 9 | PASS |

## Procedures

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 51 | staff | GetProductsDetails() | 15 rows | 15 rows | PASS |
| 52 | staff | GetProductsInPriceRange(150, 600) | prices between 150 and 600 | 6 rows | PASS |
| 53 | staff | AddProduct writes product, specification and stock | 1 | 1 | PASS |
| 54 | staff | AddProduct with width 0 is cancelled completely (ROLLBACK) | error 3819, nothing saved | 3819 Check constraint 'CHCK_dimensions' is violated. | PASS |
| 55 | staff | UpdateStock adds 4 units | 10 | 10 | PASS |
| 56 | staff | UpdateStock creates a missing stock line | 2 | 2 | PASS |
| 57 | staff | UpdateStock refuses to go below 0 | error 1644, nothing saved | 1644 Not enough stock for this operation | PASS |
| 58 | staff | TransferStock moves 3 units to another showroom | 3 | 3 | PASS |
| 59 | staff | TransferStock removes them from the first showroom | 7 | 7 | PASS |
| 60 | staff | TransferStock refuses more than the stock | error 1644, nothing saved | 1644 Not enough stock in the first showroom | PASS |
| 61 | staff | RegisterInquiry saves the inquiry and its product | 1 | 1 | PASS |
| 62 | customer | SubmitInquiry creates the customer and the inquiry | 1 | 1 | PASS |
| 63 | customer | SubmitInquiry reuses the customer who already exists | 1 | 1 | PASS |
| 64 | customer | SubmitInquiry with a bad phone creates nothing | error 3819, nothing saved | 3819 Check constraint 'CHCK_customer_phone' is violated. | PASS |

## Triggers

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 65 | admin | INSERT on products writes a log | at least 1 log | 1 logs | PASS |
| 66 | admin | UPDATE on products writes a log | at least 1 log | 1 logs | PASS |
| 67 | admin | DELETE on products writes a log | at least 1 log | 1 logs | PASS |
| 68 | admin | INSERT on inventory writes a log | at least 1 log | 3 logs | PASS |
| 69 | admin | UPDATE on inventory writes a log | at least 1 log | 2 logs | PASS |
| 70 | admin | DELETE on inventory writes a log | at least 1 log | 1 logs | PASS |
| 71 | admin | INSERT on inquiries writes a log | at least 1 log | 3 logs | PASS |
| 72 | admin | UPDATE on inquiries writes a log | at least 1 log | 2 logs | PASS |
| 73 | admin | DELETE on inquiries writes a log | at least 1 log | 3 logs | PASS |

## Permissions

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 74 | staff | Staff reads the password hashes | error 1142 | 1142 SELECT command denied to user 'sm_staff'@'localhost' for table 'users' | PASS |
| 75 | staff | Staff deletes a category | error 1142 | 1142 DELETE command denied to user 'sm_staff'@'localhost' for table 'categories' | PASS |
| 76 | staff | Staff adds a showroom | error 1142 | 1142 INSERT command denied to user 'sm_staff'@'localhost' for table 'showrooms' | PASS |
| 77 | staff | Staff reads the audit log | error 1142 | 1142 SELECT command denied to user 'sm_staff'@'localhost' for table 'audit_logs' | PASS |
| 78 | staff | Staff drops a table | error 1142 | 1142 DROP command denied to user 'sm_staff'@'localhost' for table 'products' | PASS |
| 79 | customer | Customer reads the customers table | error 1142 | 1142 SELECT command denied to user 'sm_customer'@'localhost' for table 'customers' | PASS |
| 80 | customer | Customer changes a price | error 1142 | 1142 UPDATE command denied to user 'sm_customer'@'localhost' for table 'products' | PASS |
| 81 | customer | Customer calls UpdateStock | error 1370 | 1370 execute command denied to user 'sm_customer'@'localhost' for routine 'showroom_meuble.UpdateStock' | PASS |
| 82 | login | Login account reads the products | error 1142 | 1142 SELECT command denied to user 'sm_login'@'localhost' for table 'products' | PASS |
| 83 | customer | Customer reads the catalog | accepted | accepted | PASS |
| 84 | staff | Staff reads UsersPublic (no password) | accepted | accepted | PASS |

## Security

| No | Account | Test | Expected | Result | Status |
|---|---|---|---|---|---|
| 85 | admin | SQL injection text is treated as simple text | 0 | 0 | PASS |
| 86 | login | Good password accepted | True | True | PASS |
| 87 | login | Wrong password refused | False | False | PASS |
| 88 | login | Same password gives two different hashes (salt) | different | different | PASS |

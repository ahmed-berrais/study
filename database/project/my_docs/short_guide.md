# Showroom Meuble: the short guide

## 1. The project in one minute

A **customer** sends a **request** (inquiry, quote or visit) to a **showroom** about **products**. An **employee** answers. The **inventory** says how many units each showroom has. The **audit log** remembers every change.

**The big idea:** *split* the data so nothing is repeated, *link* it with keys, *protect* it with constraints, *join* it back when we need an answer.

**One click:** screen → Python → MySQL checks (rights, constraints, triggers) → COMMIT, or ROLLBACK with a red message → screen.

## 2. The 14 tables

| Table | What it stores | Important point |
|---|---|---|
| products | SKU, name, price, active or not | The center. The price is a column here |
| categories, collections, room_types | Lists of names | Written once, products keep only the number |
| product_specifications | Material, color, size | **1:1**, because ProductID is UNIQUE |
| product_images | File names | One product, many images |
| showrooms | The shops | Phone has 8 characters |
| **inventory** | Quantity and minimum | **Junction**: product + showroom |
| customers | Name, email, phone, city | Email is UNIQUE, no login |
| inquiries | Type, status, message, visit date | One table for the 3 types of request |
| **inquiry_items** | Product, quantity, quoted price | **Junction**: inquiry + product |
| users, roles | Employees, Admin or Staff | Only the hash of the password |
| audit_logs | Who changed what, when | Written only by triggers |

## 3. The 15 relations

| Type | How we build it | Where |
|---|---|---|
| **1:1** | Foreign key + UNIQUE | products and product_specifications |
| **1:N** | Foreign key on the "many" side | category, collection, room → products; product → images; role, showroom → users; customer, showroom, user → inquiries; user → audit_logs |
| **M:N** | Junction table with a composite key | products and showrooms (inventory); inquiries and products (inquiry_items) |

| When we delete the parent | Used for | Why |
|---|---|---|
| **Refused** (default) | Category with products, customer with requests | We would lose information |
| **CASCADE** | Product → specification, images, stock. Request → its items | The child means nothing alone |
| **SET NULL** | User → requests, logs | The employee leaves, the history stays |

## 4. Normalization

| Form | Rule | Our example |
|---|---|---|
| **1NF** | One value per cell | A request with 2 products = 2 rows |
| **2NF** | Depends on the **whole** key | Quantity needs product **and** showroom, so it is in inventory |
| **3NF** | Depends **only** on the key | CategoryName depends on CategoryID, so it is in categories |

## 5. Constraints and errors

| Constraint | Example | Error |
|---|---|---|
| NOT NULL | A product needs a name | 1048 |
| PRIMARY KEY, UNIQUE | Two times SOF-0001 | 1062 |
| CHECK | Price > 0, phone has 8 characters, a visit needs a date | 3819 |
| FOREIGN KEY | Category 999 does not exist | 1452 |
| FOREIGN KEY | Delete a category that has products | 1451 |
| SIGNAL (our own error) | Not enough stock, visit in the past | 1644 |
| No permission | A customer reads the table customers | 1142 |

**ALTER TABLE** changes the columns (file 02): ADD, DROP COLUMN, CHANGE (new name), MODIFY (new type or rule), SET and DROP DEFAULT, ADD FOREIGN KEY, RENAME. **INSERT, UPDATE, DELETE** change the rows.

## 6. The queries (file 05)

Order to write: SELECT, FROM, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

| Topic | Example from the project | In words |
|---|---|---|
| Filter | `WHERE Price > 500 AND RoomTypeID = 1` | Both conditions are true |
| IN, BETWEEN | `Status IN ('New', 'In Progress')` `Price BETWEEN 200 AND 800` | In a list; between two limits, included |
| LIKE | `'S%'` `'%Carthage%'` `'_a%'` | `%` = any text, `_` = one character |
| IS NULL | `CollectionID IS NULL` | Never write `= NULL` |
| Calculations | `Quantity * QuotedPrice` `Quantity % 2 = 0` | `%` = rest of the division |
| INNER JOIN | products and categories | Only the rows with a match |
| LEFT JOIN | customers and inquiries | All customers, even with no request |
| RIGHT JOIN | products and categories | All categories, even Rugs (empty) |
| SELF JOIN | showrooms with itself | Two showrooms in the same city |
| FULL JOIN | LEFT JOIN + UNION + RIGHT JOIN | MySQL has no FULL JOIN |
| UNION / UNION ALL | Cities of customers and showrooms | Without / with duplicates |
| GROUP BY | `COUNT(p.ProductID) ... GROUP BY c.CategoryName` | One line per category |
| HAVING | `HAVING AVG(p.Price) > 500` | Filters groups. WHERE filters rows |
| Single row subquery | `Price > (SELECT AVG(Price) FROM products)` | Above the average |
| Multiple row, nested | `CustomerID IN (SELECT CustomerID FROM inquiries ...)` | In the list found by the subquery |
| ANY / ALL | `Price > ALL (SELECT Price ... CategoryID = 2)` | At least one / every value |
| EXISTS / NOT EXISTS | Products that nobody requested | At least one row / no row |
| Correlated | Most expensive product of each category | Runs again for each product |
| Subquery in FROM | Average per category, then MIN and MAX | A temporary table, needs an alias |
| INSERT ... SELECT | Copy the cheap products | No VALUES |
| REPLACE INTO | Small Stool 60, then 55 | Same key: deletes the old row, inserts the new one |

**The most useful join: the Stock screen**

```sql
SELECT p.ProductName, s.ShowroomName, i.Quantity,
       IF(i.Quantity <= i.MinQuantity, 'Order now', 'OK') AS Decision
FROM inventory AS i
INNER JOIN products AS p ON i.ProductID = p.ProductID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID;
```

inventory has only numbers. Each join changes a number into a name.

## 7. The functions (file 06)

| Family | Functions |
|---|---|
| Text | CONCAT, CONCAT_WS (with separator), LOWER, UPPER, LEFT, CHAR_LENGTH, FORMAT |
| Numbers | ROUND, CEIL (up), FLOOR (down), MOD (rest) |
| Dates | DAYNAME, MONTHNAME, QUARTER, DATE, DATE_FORMAT, ADDDATE, DATEDIFF, CURRENT_DATE |
| NULL and comparison | COALESCE (first value not NULL), IFNULL (2 values), NULLIF (NULL if equal), GREATEST |
| Choice | IF (2 results), CASE (many results) |
| System | VERSION, DATABASE, CURRENT_USER, NOW |

## 8. View, procedure, trigger, transaction, index

| Thing | In one sentence | Example | Who starts it |
|---|---|---|---|
| **View** | A saved SELECT, no data inside | `SELECT * FROM LowStockItems;` | You, SELECT |
| **Procedure** | Several saved steps | `CALL TransferStock(1, 1, 2, 2);` | You, CALL |
| **Trigger** | Runs alone when a table changes | Stock changes → a line in audit_logs | MySQL |
| **Transaction** | All or nothing | COMMIT saves, ROLLBACK cancels | Inside the procedures |
| **Index** | Like the index of a book | Search a product by name | MySQL |

**The 7 views:** ProductCatalog (public catalog), AvailableProducts (where in stock), LowStockItems (to order), CustomerInquirySummary (requests per customer), InquiryDetails (requests with names), StockValue (value per showroom), UsersPublic (users **without** the password). PriceView is a demo: update through a view, rename, drop.

**The 7 procedures**

| Procedure | What it does |
|---|---|
| GetProductsDetails, GetProductsInPriceRange | Read the catalog, without and with parameters |
| AddProduct | Fills 3 tables: products, specifications, inventory |
| UpdateStock | Adds or removes units, refuses below 0 |
| TransferStock | Removes from one showroom, adds to the other |
| RegisterInquiry | Request added by the staff |
| SubmitRequest | Request sent by a customer, creates the customer if the email is new |

**The 10 triggers:** after INSERT, UPDATE and DELETE on products, inventory and inquiries (9 for the log), and one BEFORE INSERT on inquiries that refuses a visit in the past. `OLD` = row before, `NEW` = row after.

**How to read a procedure**

| Word | Meaning |
|---|---|
| DELIMITER // | The body has many `;`, so we change the end sign |
| DECLARE, SET | Create a variable, give it a value |
| LAST_INSERT_ID() | The last ID created |
| FOR UPDATE | Locks the row, so two employees cannot take the same last unit |
| SIGNAL | We create an error |
| EXIT HANDLER, ROLLBACK, RESIGNAL | If an error happens: cancel everything, send the error to the app |

**Index:** makes search faster and writing a little slower. `EXPLAIN` shows if it is used. `LIKE 'Sofa%'` uses it, `LIKE '%Sofa%'` cannot search with it.

## 9. Security and backup

| MySQL account | Can do |
|---|---|
| sm_customer | Read the catalog, call SubmitRequest |
| sm_staff | Products, stock, customers, inquiries. Cannot delete categories, cannot see users or logs |
| sm_admin | Everything in this database |
| sm_login | Read users and roles, only to check the login |

- `GRANT` gives a right, `REVOKE` takes it back, a `ROLE` is a group of rights.
- The menu hides pages, but the real protection is in MySQL.
- **Password:** only a **hash** is stored. It cannot be reversed. The **salt** makes two equal passwords look different.
- **Backup:** `mysqldump` writes everything in one file. We restored it and the data was the same.

## 10. Python and MySQL (db.py)

```python
conn = mysql.connector.connect(...)
cursor = conn.cursor()
cursor.execute("SELECT * FROM users WHERE Email = %s", (email,))
rows = cursor.fetchall()
conn.commit()
cursor.close()
conn.close()
```

| Step | Why |
|---|---|
| connect | Opens the line, with the account of the person |
| cursor | Sends the SQL and receives the rows |
| execute with `%s` | The value stays a text: **no SQL injection** |
| fetchall | Takes the rows (only for SELECT) |
| commit / rollback | Saves / cancels (only for changes). Without commit, the change is lost |
| callproc | Same as CALL |

**Why not psycopg2?** It only works with PostgreSQL. The steps are the same.

## 11. Each screen

| Screen | Where the table comes from | Buttons |
|---|---|---|
| Catalog | View ProductCatalog, LIKE and BETWEEN | None |
| Send a request | - | SubmitRequest |
| Dashboard | COUNT, views LowStockItems, StockValue, InquiryDetails | None |
| Reports | StockValue, CustomerInquirySummary, SUM and AVG with GROUP BY | None |
| Products | products + 4 joins (LEFT for the collection) | AddProduct, 2 UPDATE in one transaction, DELETE |
| Categories | LEFT JOIN products + COUNT | INSERT, UPDATE, DELETE (admin) |
| Stock | inventory + products + showrooms | UpdateStock, TransferStock, UPDATE, DELETE |
| Customers | customers + CustomerInquirySummary | INSERT, UPDATE, DELETE |
| Inquiries | View InquiryDetails | RegisterInquiry, UPDATE, REPLACE INTO, DELETE |
| Showrooms (admin) | One table | INSERT, UPDATE, DELETE |
| Users (admin) | View UsersPublic | INSERT with hash, UPDATE, DELETE |
| Audit log (admin) | audit_logs LEFT JOIN users | None, only triggers write |

*"Items to order" are products with low stock, not customer orders.*

**Example: Karim transfers 2 sofas.** The button calls TransferStock → the transaction starts → it checks the stock → 2 rows change in inventory → the trigger writes 2 lines in audit_logs → COMMIT. If the server stops before COMMIT, MySQL cancels everything and no sofa is lost.

## 12. Questions of the professor

| Question | Short answer |
|---|---|
| Why is the quantity not in products? | It depends on the product and the showroom together |
| Is QuotedPrice redundant? | No, it is the price promised that day. The product price can change |
| INNER or LEFT JOIN? | LEFT when the link can be missing and I still want the line |
| WHERE or HAVING? | WHERE filters rows, HAVING filters groups |
| DELETE, TRUNCATE or DROP? | Some rows, all the rows, the whole table |
| Procedure or trigger? | We call a procedure, a trigger runs alone |
| Why a trigger for the log? | It also works for a change made in the terminal |
| Why not a CHECK for the visit date? | CHECK does not accept CURRENT_DATE |
| What is ACID? | All or nothing, rules stay true, users do not disturb each other, saved data stays |
| Why is RecordID not a foreign key? | It points to 3 tables, and the log stays after a delete |
| How to add orders? | 2 tables: orders and order_items |

**Not in the course, asked in the project PDF:** indexes, transactions, triggers, roles, backup, password hash. Expect questions on them.

## 13. Demo (8 minutes)

1. Show the ERD: one 1:1, one 1:N, two junction tables.
2. Terminal: `SHOW TABLES;` then `UPDATE products SET Price = -5 WHERE ProductID = 1;` → refused, 3819.
3. `SELECT * FROM LowStockItems;` and `CALL GetProductsInPriceRange(150, 600);`
4. App without login: send a quote request.
5. Karim (`karim@showroom.tn`, `Staff123!`): find the request, then remove 100 units → refused.
6. Leila (`admin@showroom.tn`, `Admin123!`): Audit log, who did what.
7. Show the tests: 89 / 89. After the demo, run the SQL scripts again.

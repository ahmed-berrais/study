# Questions the professor can ask

## Design

**Why is there a table inventory and not a column Quantity in products?**
The quantity depends on the product and the showroom together. With one column in products, we could not know the stock of each showroom.

**Where is your 1:1 relation?**
products and product_specifications. The foreign key ProductID is UNIQUE.

**Where are your M:N relations?**
products and showrooms (inventory), inquiries and products (inquiry_items). The junction table has a composite key.

**Prove the 3NF.**
1NF: one value per cell. 2NF: in inventory and inquiry_items, the columns depend on the two parts of the key. 3NF: the name of the category is in categories, not in products, so no column depends on a non-key column.

**Why is there no price in inquiry_items?**
It is already in products. A JOIN reads it, so it is written only once.

**Why is there no table for images?**
The project PDF says it is optional. To add it: one table with ProductID as a foreign key, 1:N.

**Where are the quote requests and the visit requests?**
We chose to keep one simple type: the inquiry. The customer can ask for a price or a visit in the message. To separate them later: add a column InquiryType with a CHECK (inquiry, quote, visit).

**Do we need audit_logs?**
Yes, it is in the minimum tables of the project PDF. It also shows a real use of triggers.

**Is the city a problem for 3NF?**
No. We store only the city, with no governorate or postal code that depends on it.

**Why is RecordID in audit_logs not a foreign key?**
It can point to three tables, and the log must stay when the row is deleted.

**How would you add orders?**
Two tables: orders (customer, showroom, date) and order_items (order, product, quantity, price). Nothing else changes.

## SQL

**WHERE or HAVING?** WHERE filters rows before the grouping. HAVING filters groups after.

**UNION or UNION ALL?** UNION removes the duplicates. UNION ALL keeps them and is faster.

**INNER or LEFT JOIN?** INNER gives only the rows with a match. LEFT gives all the left table, with NULL when there is no match.

**DELETE, TRUNCATE or DROP?** DELETE removes chosen rows. TRUNCATE empties the table. DROP deletes the table.

**What does REPLACE do?** It deletes the row with the same key and inserts the new one. If the key does not exist, it only inserts.

**View or table?** The view has no data, it is a saved SELECT.

**Procedure or trigger?** We call a procedure. A trigger starts alone.

**Procedure or function?** The functions of file 06 are MySQL functions that return one value inside a query. A procedure is started with CALL and can change several tables.

**Why DELIMITER?** The body has many `;`. We change the end sign so MySQL reads the full procedure.

**What is a transaction?** Several operations that succeed or fail together. COMMIT saves, ROLLBACK cancels.

**ACID?** Atomicity: all or nothing. Consistency: the rules stay true. Isolation: users do not disturb each other. Durability: after COMMIT the data stays, even after a crash.

**Why FOR UPDATE?** It locks the row until the end of the transaction. Two sellers cannot sell the same last unit.

**Why an index on ProductName?** Because we search and sort by name. EXPLAIN shows that it is used for `LIKE 'Sofa%'`. For `LIKE '%Sofa%'` it cannot be used to search.

## Python and security

**How is Python connected?** connect, cursor, execute, fetch or commit, close. Everything is in db.py.

**Why not psycopg2?** It works only with PostgreSQL. Our DBMS is MySQL. The steps are the same.

**What if you forget commit()?** The change is lost when the connection closes.

**How do you stop SQL injection?** With `%s` and a tuple of values. We never put a user text inside the SQL.

**Where are the passwords?** Only a salted hash is in the table.

**Why several MySQL accounts?** Least privilege. If the page has a mistake, MySQL still refuses.

**The passwords in config.py, is it good?** For a local demo it is acceptable. In a real company we would put them in environment variables, out of the code.

## Live test ideas

| Question | Do this | Result |
|---|---|---|
| Insert a negative price | `UPDATE products SET Price = -5 WHERE ProductID = 1;` | 3819 |
| Delete a used category | `DELETE FROM categories WHERE CategoryID = 1;` | 1451 |
| Duplicate SKU | see the demo | 1062 |
| Show a trigger | change a price, then `SELECT * FROM audit_logs;` | one new line |
| Show a rollback | `CALL TransferStock(1, 1, 2, 500);` | 1644, nothing changed |

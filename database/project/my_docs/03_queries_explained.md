# Every query explained

**Order to remember:** SELECT, FROM, JOIN ON, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

## Part A: queries

File: `2_sql/05_queries.sql`

From the simple SELECT to the transaction.

### 1. All the columns

```sql
SELECT * FROM products;
```

`*` = all the columns. It shows the full table.

*Result: 16 row(s) on the original data.*

### 2. Sorting

```sql
SELECT ProductName, Price FROM products ORDER BY Price DESC;
```

Only two columns, from the most expensive to the cheapest. `DESC` = going down.

*Result: 16 row(s) on the original data.*

### 3. DISTINCT

```sql
SELECT DISTINCT City FROM customers ORDER BY City ASC;
```

Each city one time only. `ASC` = A to Z.

*Result: 5 row(s) on the original data.*

### 4. >=

```sql
SELECT * FROM products WHERE Price >= 1500;
```

Products of 1500 TND or more.

*Result: 5 row(s) on the original data.*

### 5. Different <>

```sql
SELECT SKU, ProductName, CategoryID FROM products WHERE CategoryID <> 1;
```

All the products except the category 1 (sofas). `<>` and `!=` are the same.

*Result: 13 row(s) on the original data.*

### 6. AND

```sql
SELECT ProductName, Price FROM products WHERE Price > 500 AND RoomTypeID = 1;
```

The two conditions must be true: more than 500 TND **and** living room.

*Result: 4 row(s) on the original data.*

### 7. OR

```sql
SELECT FullName, City FROM customers WHERE City = 'Sousse' OR City = 'Sfax';
```

One true condition is enough: Sousse **or** Sfax.

*Result: 5 row(s) on the original data.*

### 8. NOT

```sql
SELECT FullName, City FROM customers WHERE NOT City = 'Tunis';
```

The opposite: every customer who is not from Tunis.

*Result: 7 row(s) on the original data.*

### 9. IN

```sql
SELECT InquiryID, Message, Status FROM inquiries WHERE Status IN ('New', 'In Progress');
```

Short way to write `Status = 'New' OR Status = 'In Progress'`.

*Result: 6 row(s) on the original data.*

### 10. BETWEEN

```sql
SELECT ProductName, Price FROM products WHERE Price BETWEEN 200 AND 800;
```

From 200 to 800. The two limits are included.

*Result: 7 row(s) on the original data.*

### 11. LIKE at the start

```sql
SELECT FullName, Email FROM customers WHERE FullName LIKE 'S%';
```

`%` = any number of characters. Names that start with S.

*Result: 2 row(s) on the original data.*

### 12. LIKE in the middle

```sql
SELECT ProductName FROM products WHERE ProductName LIKE '%Carthage%';
```

The word Carthage anywhere in the name: all the Carthage collection.

*Result: 4 row(s) on the original data.*

### 13. LIKE with _

```sql
SELECT FullName FROM customers WHERE FullName LIKE '_a%';
```

`_` = exactly one character. The second letter is `a`: Farah, Hana, Nabil, Sami.

*Result: 4 row(s) on the original data.*

### 14. LIKE with a full pattern

```sql
SELECT SKU, ProductName FROM products WHERE SKU LIKE 'S__-____';
```

S, two characters, a dash, four characters. It finds SOF-0001 and STO-0001.

*Result: 5 row(s) on the original data.*

### 15. IS NULL

```sql
SELECT ProductName FROM products WHERE CollectionID IS NULL;
```

Products without collection. We never write `= NULL`, it does not work: NULL means unknown.

*Result: 2 row(s) on the original data.*

### 16. Addition +

```sql
SELECT ProductID, ShowroomID, Quantity + 5 AS QuantityAfterDelivery FROM inventory;
```

The quantity if we receive 5 units everywhere. It only shows, it does not change the table.

*Result: 29 row(s) on the original data.*

### 17. Subtraction -

```sql
SELECT ProductID, ShowroomID, Quantity - MinQuantity AS QuantityAboveMinimum FROM inventory;
```

How far we are from the minimum. A negative number = we must order.

*Result: 29 row(s) on the original data.*

### 18. Multiplication *

```sql
SELECT ProductName, Price * 6 AS PriceForSix FROM products WHERE CategoryID = 3;
```

Price of 6 chairs, for each model of the category 3 (chairs).

*Result: 4 row(s) on the original data.*

### 19. Division /

```sql
SELECT ProductName, Price / 12 AS MonthlyPayment FROM products WHERE Price / 12 >= 100;
```

Price paid in 12 months, only when the month is 100 TND or more. The operator is in SELECT **and** in WHERE.

*Result: 7 row(s) on the original data.*

### 20. Modulus %

```sql
SELECT ProductID, ShowroomID, Quantity FROM inventory WHERE Quantity % 2 = 0;
```

`%` gives the rest of the division. Rest 0 with 2 = even quantity (products sold by pair).

*Result: 19 row(s) on the original data.*

### 21. INNER JOIN

```sql
SELECT p.ProductName, c.CategoryName, p.Price
FROM products AS p INNER JOIN categories AS c
ON p.CategoryID = c.CategoryID;
```

products has only the number of the category. The join reads the name in categories. `ON` says which columns must be equal. `p` and `c` are aliases.

*Result: 16 row(s) on the original data.*

### 22. INNER JOIN on 5 tables

```sql
SELECT i.InquiryID, c.FullName, s.ShowroomName, p.ProductName, t.Quantity
FROM inquiries AS i
INNER JOIN customers AS c ON i.CustomerID = c.CustomerID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
INNER JOIN inquiry_items AS t ON i.InquiryID = t.InquiryID
INNER JOIN products AS p ON t.ProductID = p.ProductID
ORDER BY i.InquiryID;
```

inquiries is the center. We add the customer, the showroom, the items, then the product of each item. One line = one requested product.

*Result: 17 row(s) on the original data.*

### 23. LEFT JOIN

```sql
SELECT customers.CustomerID, customers.FullName, inquiries.InquiryID
FROM customers LEFT JOIN inquiries
ON customers.CustomerID = inquiries.CustomerID;
```

**All** the customers, also those without inquiry: InquiryID is NULL for Mouna Kefi and Nabil Hamdi. INNER JOIN would hide them.

*Result: 13 row(s) on the original data.*

### 24. RIGHT JOIN

```sql
SELECT c.CategoryID, c.CategoryName, p.ProductName
FROM products AS p RIGHT JOIN categories AS c
ON p.CategoryID = c.CategoryID;
```

All the rows of the table on the right (categories). Rugs has no product, so NULL.

*Result: 17 row(s) on the original data.*

### 25. SELF JOIN

```sql
SELECT a.ShowroomName AS FirstShowroom, b.ShowroomName AS SecondShowroom, a.City
FROM showrooms AS a, showrooms AS b
WHERE a.City = b.City AND a.ShowroomID < b.ShowroomID;
```

The same table twice with two aliases, to find two showrooms in the same city. `a.ShowroomID < b.ShowroomID` avoids a pair with itself and the same pair twice.

*Result: 1 row(s) on the original data.*

### 26. FULL JOIN with UNION

```sql
SELECT p.ProductName, c.CollectionName
FROM products AS p LEFT JOIN collections AS c ON p.CollectionID = c.CollectionID
UNION
SELECT p.ProductName, c.CollectionName
FROM products AS p RIGHT JOIN collections AS c ON p.CollectionID = c.CollectionID;
```

MySQL has no FULL OUTER JOIN. LEFT JOIN gives the products without collection, RIGHT JOIN gives the collections without product (Olivier), and UNION puts them together without duplicates.

*Result: 17 row(s) on the original data.*

### 27. UNION

```sql
SELECT City FROM customers
UNION
SELECT City FROM showrooms
ORDER BY City;
```

Cities where we have a customer or a showroom. UNION removes the duplicates: 5 cities.

*Result: 5 row(s) on the original data.*

### 28. UNION ALL

```sql
SELECT City FROM customers
UNION ALL
SELECT City FROM showrooms
ORDER BY City;
```

The same query but it keeps the duplicates: 15 rows (10 customers + 5 showrooms). This was a question in the exam.

*Result: 15 row(s) on the original data.*

### 29. Aggregate functions

```sql
SELECT COUNT(ProductID) AS NumberOfProducts, MIN(Price) AS Cheapest, MAX(Price) AS MostExpensive, AVG(Price) AS AveragePrice
FROM products;
```

COUNT, MIN, MAX and AVG give one line for the whole table.

*Result: 1 row(s) on the original data.*

### 30. GROUP BY with LEFT JOIN

```sql
SELECT c.CategoryName, COUNT(p.ProductID) AS NumberOfProducts
FROM categories AS c LEFT JOIN products AS p ON c.CategoryID = p.CategoryID
GROUP BY c.CategoryName
ORDER BY COUNT(p.ProductID) DESC;
```

One line per category with its number of products. LEFT JOIN keeps Rugs with 0. We count p.ProductID and not `*`, because COUNT ignores NULL.

*Result: 7 row(s) on the original data.*

### 31. GROUP BY with SUM

```sql
SELECT ShowroomID, SUM(Quantity) AS TotalQuantity
FROM inventory
GROUP BY ShowroomID;
```

Total units in each showroom. Nabeul is not here: it has no stock line.

*Result: 4 row(s) on the original data.*

### 32. WHERE before GROUP BY

```sql
SELECT Status, COUNT(InquiryID) AS NumberOfInquiries
FROM inquiries
WHERE CreatedAt BETWEEN '2026-11-01' AND '2026-12-31 23:59:59'
GROUP BY Status;
```

WHERE chooses the rows first (November and December), then we count by status. We write 23:59:59 because CreatedAt has an hour: `'2026-12-31'` alone means midnight and loses the last day.

*Result: 4 row(s) on the original data.*

### 33. HAVING

```sql
SELECT c.CategoryName, COUNT(p.ProductID) AS NumberOfProducts, AVG(p.Price) AS AveragePrice
FROM products AS p INNER JOIN categories AS c ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName
HAVING AVG(p.Price) > 500 AND COUNT(p.ProductID) >= 2;
```

HAVING filters the **groups**, WHERE filters the **rows**. We need HAVING because AVG and COUNT exist only after the grouping.

*Result: 4 row(s) on the original data.*

### 34. Single row subquery

```sql
SELECT ProductName, Price FROM products
WHERE Price > (SELECT AVG(Price) FROM products);
```

The query in brackets runs first and gives one value (the average, 1069.54). Then we keep the products above it.

*Result: 7 row(s) on the original data.*

### 35. Multiple row subquery

```sql
SELECT FullName FROM customers
WHERE CustomerID IN (SELECT CustomerID FROM inquiries WHERE Status = 'New');
```

The subquery gives a list of customers who have a new inquiry. IN checks if the customer is in the list.

*Result: 4 row(s) on the original data.*

### 36. ANY

```sql
SELECT ProductName FROM products
WHERE ProductID = ANY (SELECT ProductID FROM inquiry_items WHERE Quantity >= 4);
```

`= ANY` is true if the product is equal to at least one value of the list: products requested 4 times or more in one inquiry.

*Result: 3 row(s) on the original data.*

### 37. ALL

```sql
SELECT ProductName, Price FROM products
WHERE Price > ALL (SELECT Price FROM products WHERE CategoryID = 2);
```

The price must be higher than **every** table price, so higher than the most expensive table (1450).

*Result: 5 row(s) on the original data.*

### 38. EXISTS

```sql
SELECT CategoryName FROM categories
WHERE EXISTS (SELECT ProductID FROM products WHERE products.CategoryID = categories.CategoryID AND Price > 1500);
```

For each category, EXISTS asks: is there at least one product over 1500? It does not read values, only yes or no.

*Result: 3 row(s) on the original data.*

### 39. NOT EXISTS

```sql
SELECT ProductName FROM products
WHERE NOT EXISTS (SELECT ProductID FROM inquiry_items WHERE inquiry_items.ProductID = products.ProductID);
```

The products that nobody requested. Same idea as "books never borrowed" in the exam.

*Result: 3 row(s) on the original data.*

### 40. Correlated subquery

```sql
SELECT p.ProductName, p.Price, p.CategoryID
FROM products AS p
WHERE p.Price = (SELECT MAX(x.Price) FROM products AS x WHERE x.CategoryID = p.CategoryID);
```

The subquery uses `p.CategoryID` from the outer query, so it runs again for each product. Result: the most expensive product of each category.

*Result: 6 row(s) on the original data.*

### 41. Subquery in SELECT

```sql
SELECT ProductName,
(SELECT SUM(Quantity) FROM inventory WHERE inventory.ProductID = products.ProductID) AS TotalStock
FROM products;
```

For each product, we calculate its total stock. NULL = the product has no stock line.

*Result: 16 row(s) on the original data.*

### 42. Nested subqueries

```sql
SELECT FullName FROM customers
WHERE CustomerID IN (SELECT CustomerID FROM inquiries
WHERE InquiryID IN (SELECT InquiryID FROM inquiry_items
WHERE ProductID IN (SELECT ProductID FROM products WHERE CategoryID = 1)));
```

Read from the inside: sofas, then inquiries with a sofa, then the customers of these inquiries.

*Result: 3 row(s) on the original data.*

### 43. Subquery in FROM

```sql
SELECT MIN(AveragePrice) AS LowestAverage, MAX(AveragePrice) AS HighestAverage
FROM (SELECT CategoryID, AVG(Price) AS AveragePrice FROM products GROUP BY CategoryID) AS category_prices;
```

The inner query makes a temporary table (derived table) with one average per category. The alias `category_prices` is required. Then we take the MIN and the MAX.

*Result: 1 row(s) on the original data.*

### 44. Practice table

```sql
CREATE TABLE low_cost_products(
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100),
    Price DECIMAL(10,3)
);
```

A small table to practice INSERT, UPDATE, DELETE and REPLACE without touching the real products.

### 45. INSERT INTO SELECT

```sql
INSERT INTO low_cost_products
SELECT ProductID, ProductName, Price FROM products
WHERE Price < (SELECT AVG(Price) FROM products);
```

We insert the result of a SELECT: the products under the average price. No VALUES.

### 46. Check

```sql
SELECT * FROM low_cost_products;
```

9 products were copied.

### 47. UPDATE with subquery

```sql
UPDATE low_cost_products SET Price = Price * 0.90
WHERE ProductID IN (SELECT ProductID FROM products WHERE CategoryID = 3);
```

10% discount for the chairs only. low_cost_products has no category, so the subquery finds the chairs in products.

### 48. DELETE with ALL

```sql
DELETE FROM low_cost_products
WHERE Price > ALL (SELECT Price FROM products WHERE Price BETWEEN 200 AND 700);
```

Deletes the products more expensive than all the products between 200 and 700 TND. The maximum is 690.900, so the armchair (711 after discount) goes out.

### 49. REPLACE INTO, syntax 1

```sql
REPLACE INTO low_cost_products (ProductID, ProductName, Price) VALUES (100, 'Small Stool', 60.000);
```

The ID 100 does not exist, so REPLACE works like INSERT: 1 row affected.

### 50. REPLACE INTO, syntax 2

```sql
REPLACE INTO low_cost_products SET ProductID = 100, ProductName = 'Small Stool', Price = 55.000;
```

The ID 100 exists now. REPLACE **deletes** the old row and inserts the new one: 2 rows affected. We do not use it on products: deleting a product would also delete its stock (CASCADE) or be refused.

### 51. Check

```sql
SELECT * FROM low_cost_products;
```

Small Stool has the new price, 55.

### 52. DROP TABLE

```sql
DROP TABLE low_cost_products;
```

Deletes the table and its data. DELETE only removes rows.

### 53. START TRANSACTION

```sql
START TRANSACTION;
```

From here, nothing is final until COMMIT.

### 54. First change

```sql
UPDATE inventory SET Quantity = Quantity - 2 WHERE ProductID = 1 AND ShowroomID = 1;
```

We take 2 sofas out of the showroom 1.

### 55. Second change

```sql
UPDATE inventory SET Quantity = Quantity + 2 WHERE ProductID = 1 AND ShowroomID = 2;
```

We add them to the showroom 2. If the server stops between the two, 2 sofas would disappear. This is why we need a transaction.

### 56. Check inside

```sql
SELECT ShowroomID, Quantity FROM inventory WHERE ProductID = 1;
```

We see 6 and 7: our session sees its own changes.

*Result: 3 row(s) on the original data.*

### 57. ROLLBACK

```sql
ROLLBACK;
```

We cancel everything. COMMIT would save it.

### 58. Check after

```sql
SELECT ShowroomID, Quantity FROM inventory WHERE ProductID = 1;
```

8 and 5 again, as before.

*Result: 3 row(s) on the original data.*

## Part B: functions

File: `2_sql/06_functions.sql`

A function does an operation and returns a result. These are the MySQL functions of the course.

### 1. CONCAT, LOWER, UPPER

```sql
SELECT CONCAT(LOWER(p.ProductName), '-', t.Quantity, '-', UPPER(i.Status)) AS InquiryLine
FROM inquiry_items AS t
INNER JOIN products AS p ON t.ProductID = p.ProductID
INNER JOIN inquiries AS i ON t.InquiryID = i.InquiryID;
```

Same as Lab 14: `sofa carthage 3 seats-1-CLOSED`. CONCAT glues texts, LOWER = small letters, UPPER = capital letters.

*Result: 17 row(s) on the original data.*

### 2. CONCAT_WS

```sql
SELECT CONCAT_WS(', ', Address, City, Phone) AS FullAddress FROM showrooms;
```

WS = with separator. The first value (`, `) is put between the others.

*Result: 5 row(s) on the original data.*

### 3. LEFT, CHAR_LENGTH

```sql
SELECT SKU, LEFT(SKU, 3) AS Family, CHAR_LENGTH(ProductName) AS NameLength FROM products;
```

The first 3 letters of the SKU, and the number of characters of the name.

*Result: 16 row(s) on the original data.*

### 4. FORMAT

```sql
SELECT ProductName, FORMAT(Price, 2) AS FormattedPrice FROM products;
```

1890.000 becomes 1,890.00. The result is a **text**, only for display.

*Result: 16 row(s) on the original data.*

### 5. ROUND

```sql
SELECT ProductName, ROUND(Price * 0.05, 2) AS HandlingCost FROM products;
```

5% handling cost with 2 decimals, like Lab 14.

*Result: 16 row(s) on the original data.*

### 6. CEIL

```sql
SELECT ProductName, CEIL(Price - (Price * 5 / 100)) AS AfterDiscount FROM products WHERE CategoryID = 1;
```

5% discount, rounded **up** to the integer: 1795.5 gives 1796.

*Result: 3 row(s) on the original data.*

### 7. FLOOR, MOD

```sql
SELECT ProductName, FLOOR(Price / 12) AS MonthlyPayment, MOD(ProductID, 2) AS OddOrEven FROM products;
```

FLOOR rounds **down**. MOD(x, 2) is the same as `x % 2`: 1 = odd, 0 = even.

*Result: 16 row(s) on the original data.*

### 8. DAYNAME

```sql
SELECT InquiryID, CreatedAt, DAYNAME(CreatedAt) AS InquiryDay FROM inquiries;
```

The day of the week of the inquiry: Monday, Saturday...

*Result: 11 row(s) on the original data.*

### 9. DATE_FORMAT, ADDDATE, DATE

```sql
SELECT InquiryID, DATE_FORMAT(CreatedAt, '%d/%m/%Y') AS InquiryDate, ADDDATE(DATE(CreatedAt), INTERVAL 7 DAY) AS AnswerBefore
FROM inquiries;
```

DATE_FORMAT changes the look of the date. DATE removes the hour. ADDDATE adds 7 days: the limit for the answer.

*Result: 11 row(s) on the original data.*

### 10. DATEDIFF, CURRENT_DATE

```sql
SELECT InquiryID, DATEDIFF(CURRENT_DATE, CreatedAt) AS DaysWaiting FROM inquiries WHERE Status = 'New';
```

Number of days between today and the inquiry. This result changes every day. The dashboard uses it.

*Result: 4 row(s) on the original data.*

### 11. QUARTER, MONTHNAME

```sql
SELECT QUARTER(CreatedAt) AS QuarterNumber, MONTHNAME(CreatedAt) AS MonthLabel, COUNT(InquiryID) AS NumberOfInquiries
FROM inquiries
GROUP BY QUARTER(CreatedAt), MONTHNAME(CreatedAt);
```

Inquiries by quarter and month. Every non-aggregate column of SELECT must be in GROUP BY.

*Result: 3 row(s) on the original data.*

### 12. COALESCE

```sql
SELECT p.ProductName, COALESCE(c.CollectionName, 'NO COLLECTION') AS CollectionName
FROM products AS p LEFT JOIN collections AS c ON p.CollectionID = c.CollectionID;
```

The first value that is not NULL: the name, or the text NO COLLECTION.

*Result: 16 row(s) on the original data.*

### 13. IFNULL

```sql
SELECT i.InquiryID, IFNULL(u.FullName, 'Not assigned') AS Employee
FROM inquiries AS i LEFT JOIN users AS u ON i.UserID = u.UserID;
```

Same idea with exactly two values. The employee, or Not assigned.

*Result: 11 row(s) on the original data.*

### 14. NULLIF

```sql
SELECT InquiryID, NULLIF(Status, 'Closed') AS OpenStatus FROM inquiries;
```

NULL if the two values are equal. Closed becomes NULL, the others stay.

*Result: 11 row(s) on the original data.*

### 15. GREATEST

```sql
SELECT ProductName, GREATEST(Price - 100, 100) AS PriceWithVoucher FROM products;
```

The biggest value. A voucher of 100 TND, but the price never goes under 100.

*Result: 16 row(s) on the original data.*

### 16. IF

```sql
SELECT ProductID, ShowroomID, Quantity, IF(Quantity <= MinQuantity, 'Order now', 'OK') AS Decision FROM inventory;
```

IF(condition, value if true, value if false). It says when to order.

*Result: 29 row(s) on the original data.*

### 17. CASE

```sql
SELECT ProductName, Price,
CASE
    WHEN Price < 500 THEN 'Low'
    WHEN Price < 1500 THEN 'Medium'
    ELSE 'High'
END AS PriceLevel
FROM products;
```

Several conditions, read from the top. The first true one wins.

*Result: 16 row(s) on the original data.*

### 18. System functions

```sql
SELECT VERSION(), DATABASE(), CURRENT_USER(), NOW();
```

Version of MySQL, current database, account, date and hour.

*Result: 1 row(s) on the original data.*

## Part C: reports

File: `2_sql/11_reports.sql`

Simple reports with queries and views.

### 1. Stock value

```sql
SELECT ShowroomName, TotalUnits, FORMAT(TotalValue, 3) AS StockValueTND FROM StockValue ORDER BY TotalValue DESC;
```

Reads the view StockValue, the biggest value first.

### 2. Products to order

```sql
SELECT ShowroomName, COUNT(ProductID) AS ProductsToOrder FROM LowStockItems GROUP BY ShowroomName;
```

Counts the low stock items per showroom, from the view LowStockItems.

### 3. Most requested products

```sql
SELECT p.ProductName, SUM(t.Quantity) AS TotalRequested
FROM inquiry_items AS t INNER JOIN products AS p ON t.ProductID = p.ProductID
GROUP BY p.ProductName
ORDER BY SUM(t.Quantity) DESC, p.ProductName
LIMIT 5;
```

SUM of the quantities by product. LIMIT 5 keeps the first five.

### 4. Inquiries by month

```sql
SELECT DATE_FORMAT(CreatedAt, '%Y-%m') AS InquiryMonth, COUNT(InquiryID) AS NumberOfInquiries
FROM inquiries
GROUP BY DATE_FORMAT(CreatedAt, '%Y-%m')
ORDER BY InquiryMonth;
```

DATE_FORMAT with `%Y-%m` gives 2026-11, so we group by month.

### 5. Estimated total of each inquiry

```sql
SELECT i.InquiryID, c.FullName, SUM(t.Quantity * p.Price) AS EstimatedTotal
FROM inquiries AS i
INNER JOIN customers AS c ON i.CustomerID = c.CustomerID
INNER JOIN inquiry_items AS t ON i.InquiryID = t.InquiryID
INNER JOIN products AS p ON t.ProductID = p.ProductID
GROUP BY i.InquiryID, c.FullName;
```

Quantity x price of the product, added for each inquiry. inquiry_items has no price, so we join products.

### 6. Work of each employee

```sql
SELECT u.FullName, COUNT(i.InquiryID) AS HandledInquiries
FROM users AS u LEFT JOIN inquiries AS i ON u.UserID = i.UserID
GROUP BY u.FullName
ORDER BY HandledInquiries DESC;
```

LEFT JOIN so an employee without inquiry appears with 0.

### 7. Audit summary

```sql
SELECT TableName, ActionType, COUNT(LogID) AS NumberOfActions
FROM audit_logs
GROUP BY TableName, ActionType;
```

How many actions by table. Empty after the installation, because the triggers are created after the data. Use the app, then run it again.

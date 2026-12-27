USE showroom_meuble;

SELECT * FROM products;

SELECT ProductName, Price FROM products ORDER BY Price DESC;

SELECT DISTINCT City FROM customers ORDER BY City ASC;

SELECT * FROM products WHERE Price >= 1500;

SELECT SKU, ProductName, CategoryID FROM products WHERE CategoryID <> 1;

SELECT ProductName, Price FROM products WHERE Price > 500 AND RoomTypeID = 1;

SELECT FullName, City FROM customers WHERE City = 'Sousse' OR City = 'Sfax';

SELECT FullName, City FROM customers WHERE NOT City = 'Tunis';

SELECT InquiryID, InquiryType, Status FROM inquiries WHERE Status IN ('New', 'In Progress');

SELECT ProductName, Price FROM products WHERE Price BETWEEN 200 AND 800;

SELECT FullName, Email FROM customers WHERE FullName LIKE 'S%';

SELECT ProductName FROM products WHERE ProductName LIKE '%Carthage%';

SELECT FullName FROM customers WHERE FullName LIKE '_a%';

SELECT SKU, ProductName FROM products WHERE SKU LIKE 'S__-____';

SELECT ProductName FROM products WHERE CollectionID IS NULL;

SELECT ProductID, ShowroomID, Quantity + 5 AS QuantityAfterDelivery FROM inventory;

SELECT ProductID, ShowroomID, Quantity - MinQuantity AS QuantityAboveMinimum FROM inventory;

SELECT InquiryID, ProductID, Quantity * QuotedPrice AS LineTotal
FROM inquiry_items
WHERE QuotedPrice IS NOT NULL;

SELECT ProductName, Price / 12 AS MonthlyPayment FROM products WHERE Price / 12 >= 100;

SELECT ProductID, ShowroomID, Quantity FROM inventory WHERE Quantity % 2 = 0;

SELECT p.ProductName, c.CategoryName, p.Price
FROM products AS p INNER JOIN categories AS c
ON p.CategoryID = c.CategoryID;

SELECT i.InquiryID, c.FullName, s.ShowroomName, p.ProductName, t.Quantity
FROM inquiries AS i
INNER JOIN customers AS c ON i.CustomerID = c.CustomerID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
INNER JOIN inquiry_items AS t ON i.InquiryID = t.InquiryID
INNER JOIN products AS p ON t.ProductID = p.ProductID
ORDER BY i.InquiryID;

SELECT customers.CustomerID, customers.FullName, inquiries.InquiryID
FROM customers LEFT JOIN inquiries
ON customers.CustomerID = inquiries.CustomerID;

SELECT c.CategoryID, c.CategoryName, p.ProductName
FROM products AS p RIGHT JOIN categories AS c
ON p.CategoryID = c.CategoryID;

SELECT a.ShowroomName AS FirstShowroom, b.ShowroomName AS SecondShowroom, a.City
FROM showrooms AS a, showrooms AS b
WHERE a.City = b.City AND a.ShowroomID < b.ShowroomID;

SELECT p.ProductName, c.CollectionName
FROM products AS p LEFT JOIN collections AS c ON p.CollectionID = c.CollectionID
UNION
SELECT p.ProductName, c.CollectionName
FROM products AS p RIGHT JOIN collections AS c ON p.CollectionID = c.CollectionID;

SELECT City FROM customers
UNION
SELECT City FROM showrooms
ORDER BY City;

SELECT City FROM customers
UNION ALL
SELECT City FROM showrooms
ORDER BY City;

SELECT COUNT(ProductID) AS NumberOfProducts, MIN(Price) AS Cheapest, MAX(Price) AS MostExpensive, AVG(Price) AS AveragePrice
FROM products;

SELECT c.CategoryName, COUNT(p.ProductID) AS NumberOfProducts
FROM categories AS c LEFT JOIN products AS p ON c.CategoryID = p.CategoryID
GROUP BY c.CategoryName
ORDER BY COUNT(p.ProductID) DESC;

SELECT ShowroomID, SUM(Quantity) AS TotalQuantity
FROM inventory
GROUP BY ShowroomID;

SELECT Status, COUNT(InquiryID) AS NumberOfInquiries
FROM inquiries
WHERE CreatedAt BETWEEN '2026-11-01' AND '2026-12-31 23:59:59'
GROUP BY Status;

SELECT c.CategoryName, COUNT(p.ProductID) AS NumberOfProducts, AVG(p.Price) AS AveragePrice
FROM products AS p INNER JOIN categories AS c ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName
HAVING AVG(p.Price) > 500 AND COUNT(p.ProductID) >= 2;

SELECT ProductName, Price FROM products
WHERE Price > (SELECT AVG(Price) FROM products);

SELECT FullName FROM customers
WHERE CustomerID IN (SELECT CustomerID FROM inquiries WHERE InquiryType = 'Quote');

SELECT ProductName FROM products
WHERE ProductID = ANY (SELECT ProductID FROM inquiry_items WHERE Quantity >= 4);

SELECT ProductName, Price FROM products
WHERE Price > ALL (SELECT Price FROM products WHERE CategoryID = 2);

SELECT CategoryName FROM categories
WHERE EXISTS (SELECT ProductID FROM products WHERE products.CategoryID = categories.CategoryID AND Price > 1500);

SELECT ProductName FROM products
WHERE NOT EXISTS (SELECT ProductID FROM inquiry_items WHERE inquiry_items.ProductID = products.ProductID);

SELECT p.ProductName, p.Price, p.CategoryID
FROM products AS p
WHERE p.Price = (SELECT MAX(x.Price) FROM products AS x WHERE x.CategoryID = p.CategoryID);

SELECT ProductName,
(SELECT SUM(Quantity) FROM inventory WHERE inventory.ProductID = products.ProductID) AS TotalStock
FROM products;

SELECT FullName FROM customers
WHERE CustomerID IN (SELECT CustomerID FROM inquiries
WHERE InquiryID IN (SELECT InquiryID FROM inquiry_items
WHERE ProductID IN (SELECT ProductID FROM products WHERE CategoryID = 1)));

SELECT MIN(AveragePrice) AS LowestAverage, MAX(AveragePrice) AS HighestAverage
FROM (SELECT CategoryID, AVG(Price) AS AveragePrice FROM products GROUP BY CategoryID) AS category_prices;

CREATE TABLE low_cost_products(
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100),
    Price DECIMAL(10,3)
);

INSERT INTO low_cost_products
SELECT ProductID, ProductName, Price FROM products
WHERE Price < (SELECT AVG(Price) FROM products);

SELECT * FROM low_cost_products;

UPDATE low_cost_products SET Price = Price * 0.90
WHERE ProductID IN (SELECT ProductID FROM products WHERE CategoryID = 3);

DELETE FROM low_cost_products
WHERE Price > ALL (SELECT Price FROM products WHERE Price BETWEEN 200 AND 700);

REPLACE INTO low_cost_products (ProductID, ProductName, Price) VALUES (100, 'Small Stool', 60.000);

REPLACE INTO low_cost_products SET ProductID = 100, ProductName = 'Small Stool', Price = 55.000;

SELECT * FROM low_cost_products;

DROP TABLE low_cost_products;

START TRANSACTION;
UPDATE inventory SET Quantity = Quantity - 2 WHERE ProductID = 1 AND ShowroomID = 1;
UPDATE inventory SET Quantity = Quantity + 2 WHERE ProductID = 1 AND ShowroomID = 2;
SELECT ShowroomID, Quantity FROM inventory WHERE ProductID = 1;
ROLLBACK;
SELECT ShowroomID, Quantity FROM inventory WHERE ProductID = 1;

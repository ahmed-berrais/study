USE showroom_meuble;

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

CREATE VIEW AvailableProducts AS
SELECT p.SKU, p.ProductName, p.Price, s.ShowroomName, s.City, i.Quantity
FROM products AS p
INNER JOIN inventory AS i ON p.ProductID = i.ProductID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
WHERE p.IsActive = 1 AND i.Quantity > 0;

CREATE VIEW LowStockItems AS
SELECT p.ProductID, p.SKU, p.ProductName, s.ShowroomName, i.Quantity, i.MinQuantity
FROM inventory AS i
INNER JOIN products AS p ON i.ProductID = p.ProductID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
WHERE i.Quantity <= i.MinQuantity;

CREATE VIEW CustomerInquirySummary AS
SELECT c.CustomerID, c.FullName, c.City, COUNT(i.InquiryID) AS TotalInquiries,
COUNT(IF(i.InquiryType = 'Quote', 1, NULL)) AS Quotes,
COUNT(IF(i.InquiryType = 'Visit', 1, NULL)) AS Visits,
MAX(i.CreatedAt) AS LastInquiry
FROM customers AS c LEFT JOIN inquiries AS i ON c.CustomerID = i.CustomerID
GROUP BY c.CustomerID, c.FullName, c.City;

CREATE VIEW InquiryDetails AS
SELECT i.InquiryID, i.InquiryType, i.Status, i.Message, i.VisitDate, i.CreatedAt,
c.CustomerID, c.FullName AS Customer, c.Phone, s.ShowroomID, s.ShowroomName,
i.UserID, COALESCE(u.FullName, 'Not assigned') AS Employee
FROM inquiries AS i
INNER JOIN customers AS c ON i.CustomerID = c.CustomerID
INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
LEFT JOIN users AS u ON i.UserID = u.UserID;

CREATE VIEW StockValue AS
SELECT s.ShowroomName, SUM(i.Quantity) AS TotalUnits, SUM(i.Quantity * p.Price) AS TotalValue
FROM showrooms AS s
INNER JOIN inventory AS i ON s.ShowroomID = i.ShowroomID
INNER JOIN products AS p ON i.ProductID = p.ProductID
GROUP BY s.ShowroomName;

CREATE VIEW UsersPublic AS
SELECT u.UserID, u.FullName, u.Email, r.RoleName, s.ShowroomName, u.IsActive
FROM users AS u
INNER JOIN roles AS r ON u.RoleID = r.RoleID
LEFT JOIN showrooms AS s ON u.ShowroomID = s.ShowroomID;

SELECT * FROM ProductCatalog;
SELECT * FROM AvailableProducts;
SELECT * FROM LowStockItems;
SELECT * FROM CustomerInquirySummary;
SELECT * FROM InquiryDetails;
SELECT * FROM StockValue;
SELECT * FROM UsersPublic;

CREATE VIEW PriceView AS
SELECT ProductID, SKU, Price FROM products;

UPDATE PriceView SET Price = 430.000 WHERE ProductID = 5;

SELECT ProductID, ProductName, Price FROM products WHERE ProductID = 5;

UPDATE PriceView SET Price = 420.000 WHERE ProductID = 5;

RENAME TABLE PriceView TO ProductPriceView;

DROP VIEW ProductPriceView;

SHOW FULL TABLES WHERE Table_type = 'VIEW';

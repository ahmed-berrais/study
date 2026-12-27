USE showroom_meuble;

SELECT ShowroomName, TotalUnits, FORMAT(TotalValue, 3) AS StockValueTND FROM StockValue ORDER BY TotalValue DESC;

SELECT ShowroomName, COUNT(ProductID) AS ProductsToOrder FROM LowStockItems GROUP BY ShowroomName;

SELECT p.ProductName, SUM(t.Quantity) AS TotalRequested
FROM inquiry_items AS t INNER JOIN products AS p ON t.ProductID = p.ProductID
GROUP BY p.ProductName
ORDER BY SUM(t.Quantity) DESC, p.ProductName
LIMIT 5;

SELECT DATE_FORMAT(CreatedAt, '%Y-%m') AS InquiryMonth, InquiryType, COUNT(InquiryID) AS NumberOfInquiries
FROM inquiries
GROUP BY DATE_FORMAT(CreatedAt, '%Y-%m'), InquiryType
ORDER BY InquiryMonth;

SELECT i.InquiryID, c.FullName, SUM(t.Quantity * t.QuotedPrice) AS QuoteTotal
FROM inquiries AS i
INNER JOIN customers AS c ON i.CustomerID = c.CustomerID
INNER JOIN inquiry_items AS t ON i.InquiryID = t.InquiryID
WHERE i.InquiryType = 'Quote'
GROUP BY i.InquiryID, c.FullName;

SELECT u.FullName, COUNT(i.InquiryID) AS HandledInquiries
FROM users AS u LEFT JOIN inquiries AS i ON u.UserID = i.UserID
GROUP BY u.FullName
ORDER BY HandledInquiries DESC;

SELECT TableName, ActionType, COUNT(LogID) AS NumberOfActions
FROM audit_logs
GROUP BY TableName, ActionType;

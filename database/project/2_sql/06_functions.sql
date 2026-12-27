USE showroom_meuble;

SELECT CONCAT(LOWER(p.ProductName), '-', t.Quantity, '-', UPPER(i.Status)) AS InquiryLine
FROM inquiry_items AS t
INNER JOIN products AS p ON t.ProductID = p.ProductID
INNER JOIN inquiries AS i ON t.InquiryID = i.InquiryID;

SELECT CONCAT_WS(', ', Address, City, Phone) AS FullAddress FROM showrooms;

SELECT SKU, LEFT(SKU, 3) AS Family, CHAR_LENGTH(ProductName) AS NameLength FROM products;

SELECT ProductName, FORMAT(Price, 2) AS FormattedPrice FROM products;

SELECT ProductName, ROUND(Price * 0.05, 2) AS HandlingCost FROM products;

SELECT ProductName, CEIL(Price - (Price * 5 / 100)) AS AfterDiscount FROM products WHERE CategoryID = 1;

SELECT ProductName, FLOOR(Price / 12) AS MonthlyPayment, MOD(ProductID, 2) AS OddOrEven FROM products;

SELECT InquiryID, CreatedAt, DAYNAME(CreatedAt) AS InquiryDay FROM inquiries;

SELECT InquiryID, DATE_FORMAT(CreatedAt, '%d/%m/%Y') AS InquiryDate, ADDDATE(DATE(CreatedAt), INTERVAL 7 DAY) AS AnswerBefore
FROM inquiries;

SELECT InquiryID, DATEDIFF(CURRENT_DATE, CreatedAt) AS DaysWaiting FROM inquiries WHERE Status = 'New';

SELECT QUARTER(CreatedAt) AS QuarterNumber, MONTHNAME(CreatedAt) AS MonthLabel, COUNT(InquiryID) AS NumberOfInquiries
FROM inquiries
GROUP BY QUARTER(CreatedAt), MONTHNAME(CreatedAt);

SELECT p.ProductName, COALESCE(c.CollectionName, 'NO COLLECTION') AS CollectionName
FROM products AS p LEFT JOIN collections AS c ON p.CollectionID = c.CollectionID;

SELECT i.InquiryID, IFNULL(u.FullName, 'Not assigned') AS Employee
FROM inquiries AS i LEFT JOIN users AS u ON i.UserID = u.UserID;

SELECT InquiryID, NULLIF(Status, 'Closed') AS OpenStatus FROM inquiries;

SELECT ProductName, GREATEST(Price - 100, 100) AS PriceWithVoucher FROM products;

SELECT ProductID, ShowroomID, Quantity, IF(Quantity <= MinQuantity, 'Order now', 'OK') AS Decision FROM inventory;

SELECT ProductName, Price,
CASE
    WHEN Price < 500 THEN 'Low'
    WHEN Price < 1500 THEN 'Medium'
    ELSE 'High'
END AS PriceLevel
FROM products;

SELECT VERSION(), DATABASE(), CURRENT_USER(), NOW();

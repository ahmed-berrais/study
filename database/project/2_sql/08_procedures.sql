USE showroom_meuble;

CREATE PROCEDURE GetProductsDetails()
SELECT * FROM ProductCatalog;

CREATE PROCEDURE GetProductsInPriceRange(MinimumValue DECIMAL(10,3), MaximumValue DECIMAL(10,3))
SELECT * FROM ProductCatalog WHERE Price BETWEEN MinimumValue AND MaximumValue ORDER BY Price;

DELIMITER //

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

DELIMITER ;

CALL GetProductsDetails();
CALL GetProductsInPriceRange(150, 600);

SHOW PROCEDURE STATUS WHERE Db = 'showroom_meuble';

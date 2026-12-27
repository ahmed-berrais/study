USE showroom_meuble;

DELIMITER //

CREATE TRIGGER products_after_insert AFTER INSERT ON products
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('products', 'INSERT', NEW.ProductID, CONCAT('New product ', NEW.SKU, ' price ', NEW.Price), @app_user_id, USER());
END //

CREATE TRIGGER products_after_update AFTER UPDATE ON products
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('products', 'UPDATE', NEW.ProductID, CONCAT(NEW.SKU, ' price ', OLD.Price, ' -> ', NEW.Price, ', active ', OLD.IsActive, ' -> ', NEW.IsActive), @app_user_id, USER());
END //

CREATE TRIGGER products_after_delete AFTER DELETE ON products
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('products', 'DELETE', OLD.ProductID, CONCAT('Deleted product ', OLD.SKU), @app_user_id, USER());
END //

CREATE TRIGGER inventory_after_insert AFTER INSERT ON inventory
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('inventory', 'INSERT', NEW.ProductID, CONCAT('Showroom ', NEW.ShowroomID, ' starts with ', NEW.Quantity), @app_user_id, USER());
END //

CREATE TRIGGER inventory_after_update AFTER UPDATE ON inventory
FOR EACH ROW
BEGIN
    IF OLD.Quantity <> NEW.Quantity THEN
        INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
        VALUES ('inventory', 'UPDATE', NEW.ProductID, CONCAT('Showroom ', NEW.ShowroomID, ' quantity ', OLD.Quantity, ' -> ', NEW.Quantity), @app_user_id, USER());
    END IF;
END //

CREATE TRIGGER inventory_after_delete AFTER DELETE ON inventory
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('inventory', 'DELETE', OLD.ProductID, CONCAT('Showroom ', OLD.ShowroomID, ' removed, quantity was ', OLD.Quantity), @app_user_id, USER());
END //

CREATE TRIGGER inquiries_before_insert BEFORE INSERT ON inquiries
FOR EACH ROW
BEGIN
    IF NEW.VisitDate < CURRENT_DATE THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'The visit date cannot be in the past';
    END IF;
END //

CREATE TRIGGER inquiries_after_insert AFTER INSERT ON inquiries
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('inquiries', 'INSERT', NEW.InquiryID, CONCAT('New ', NEW.InquiryType, ' from customer ', NEW.CustomerID), @app_user_id, USER());
END //

CREATE TRIGGER inquiries_after_update AFTER UPDATE ON inquiries
FOR EACH ROW
BEGIN
    IF OLD.Status <> NEW.Status THEN
        INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
        VALUES ('inquiries', 'UPDATE', NEW.InquiryID, CONCAT('Status ', OLD.Status, ' -> ', NEW.Status), @app_user_id, USER());
    END IF;
END //

CREATE TRIGGER inquiries_after_delete AFTER DELETE ON inquiries
FOR EACH ROW
BEGIN
    INSERT INTO audit_logs (TableName, ActionType, RecordID, Details, UserID, DbUser)
    VALUES ('inquiries', 'DELETE', OLD.InquiryID, CONCAT('Deleted ', OLD.InquiryType, ' of customer ', OLD.CustomerID), @app_user_id, USER());
END //

DELIMITER ;

SHOW TRIGGERS;

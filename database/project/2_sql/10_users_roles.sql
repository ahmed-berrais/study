USE showroom_meuble;

DROP USER IF EXISTS 'sm_admin'@'localhost', 'sm_staff'@'localhost', 'sm_customer'@'localhost', 'sm_login'@'localhost';
DROP ROLE IF EXISTS 'showroom_admin', 'showroom_staff', 'showroom_customer';

CREATE ROLE 'showroom_admin', 'showroom_staff', 'showroom_customer';

GRANT ALL PRIVILEGES ON showroom_meuble.* TO 'showroom_admin';

GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.products TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.product_specifications TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.product_images TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.inventory TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.customers TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.inquiries TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.inquiry_items TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.categories TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.collections TO 'showroom_staff';
GRANT SELECT, INSERT, UPDATE, DELETE ON showroom_meuble.room_types TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.showrooms TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.ProductCatalog TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.AvailableProducts TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.LowStockItems TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.CustomerInquirySummary TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.InquiryDetails TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.StockValue TO 'showroom_staff';
GRANT SELECT ON showroom_meuble.UsersPublic TO 'showroom_staff';
GRANT EXECUTE ON showroom_meuble.* TO 'showroom_staff';

REVOKE DELETE ON showroom_meuble.categories FROM 'showroom_staff';
REVOKE DELETE ON showroom_meuble.collections FROM 'showroom_staff';
REVOKE DELETE ON showroom_meuble.room_types FROM 'showroom_staff';

GRANT SELECT ON showroom_meuble.ProductCatalog TO 'showroom_customer';
GRANT SELECT ON showroom_meuble.AvailableProducts TO 'showroom_customer';
GRANT SELECT ON showroom_meuble.showrooms TO 'showroom_customer';
GRANT EXECUTE ON PROCEDURE showroom_meuble.SubmitRequest TO 'showroom_customer';

CREATE USER 'sm_admin'@'localhost' IDENTIFIED BY 'Admin#Meuble26';
CREATE USER 'sm_staff'@'localhost' IDENTIFIED BY 'Staff#Meuble26';
CREATE USER 'sm_customer'@'localhost' IDENTIFIED BY 'Client#Meuble26';
CREATE USER 'sm_login'@'localhost' IDENTIFIED BY 'Login#Meuble26';

GRANT 'showroom_admin' TO 'sm_admin'@'localhost';
GRANT 'showroom_staff' TO 'sm_staff'@'localhost';
GRANT 'showroom_customer' TO 'sm_customer'@'localhost';

GRANT SELECT ON showroom_meuble.users TO 'sm_login'@'localhost';
GRANT SELECT ON showroom_meuble.roles TO 'sm_login'@'localhost';

SET DEFAULT ROLE ALL TO 'sm_admin'@'localhost', 'sm_staff'@'localhost', 'sm_customer'@'localhost';

SHOW GRANTS FOR 'showroom_staff';
SHOW GRANTS FOR 'showroom_customer';
SHOW GRANTS FOR 'sm_staff'@'localhost' USING 'showroom_staff';

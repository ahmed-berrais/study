import sys
from pathlib import Path

import mysql.connector
from mysql.connector import Error

sys.path.append(str(Path(__file__).parent.parent / "3_app"))

from auth import check_password, hash_password
from db import get_connection

results = []


def save(group, account, description, expected, result, ok):
    results.append((group, account, description, expected, result, "PASS" if ok else "FAIL"))


def accepted(group, account, description, steps, check=None, expected=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        for query, params in steps:
            cursor.execute(query, params)
            if cursor.with_rows:
                cursor.fetchall()
        if check:
            cursor.execute(check)
            value = cursor.fetchone()
            save(group, account, description, str(expected), str(value), value == expected)
        else:
            save(group, account, description, "accepted", "accepted", True)
    except Error as error:
        save(group, account, description, "accepted", f"{error.errno} {error.msg}", False)
    finally:
        conn.rollback()
        cursor.close()
        conn.close()


def rejected(group, account, description, code, query, params=()):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        if cursor.with_rows:
            cursor.fetchall()
        save(group, account, description, f"error {code}", "accepted", False)
    except Error as error:
        save(group, account, description, f"error {code}", f"{error.errno} {error.msg}", error.errno == code)
    finally:
        conn.rollback()
        cursor.close()
        conn.close()


def call(account, name, params):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.callproc(name, params)
        rows = []
        for result in cursor.stored_results():
            rows += result.fetchall()
        return rows
    finally:
        cursor.close()
        conn.close()


def value(query, params=()):
    conn = get_connection("admin")
    cursor = conn.cursor()
    cursor.execute(query, params)
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row[0] if row else None


def write(query, params=()):
    conn = get_connection("admin")
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    cursor.close()
    conn.close()


NEW_PRODUCT = ("INSERT INTO products (SKU, ProductName, Price, CategoryID, RoomTypeID) VALUES ('TST-0001', 'Test Sofa', 100, 1, 1)", ())
NEW_CUSTOMER = ("INSERT INTO customers (FullName, Email, Phone, City) VALUES ('Test Client', 'test@email.com', '20000000', 'Sousse')", ())
NEW_INQUIRY = ("INSERT INTO inquiries (InquiryID, InquiryType, Message, CustomerID, ShowroomID) VALUES (9000, 'Inquiry', 'Test', 1, 1)", ())
NEW_SHOWROOM = ("INSERT INTO showrooms (ShowroomName, Address, City, Phone, Email) VALUES ('Test Showroom', 'Street 1', 'Gabes', '75000000', 'gabes@showroom.tn')", ())
NEW_USER = ("INSERT INTO users (FullName, Email, PasswordHash, RoleID) VALUES ('Test User', 'test@showroom.tn', 'x$y', 2)", ())
NEW_STOCK = ("INSERT INTO inventory (ProductID, ShowroomID, Quantity) VALUES (1, 5, 4)", ())

accepted("CRUD", "staff", "Create a product", [NEW_PRODUCT], "SELECT ProductName FROM products WHERE SKU = 'TST-0001'", ("Test Sofa",))
accepted("CRUD", "staff", "Update a product", [NEW_PRODUCT, ("UPDATE products SET Price = 150 WHERE SKU = 'TST-0001'", ())],
         "SELECT Price = 150 FROM products WHERE SKU = 'TST-0001'", (1,))
accepted("CRUD", "staff", "Delete a product", [NEW_PRODUCT, ("DELETE FROM products WHERE SKU = 'TST-0001'", ())],
         "SELECT COUNT(*) FROM products WHERE SKU = 'TST-0001'", (0,))
accepted("CRUD", "staff", "Create a category", [("INSERT INTO categories (CategoryName) VALUES ('Mirrors')", ())],
         "SELECT COUNT(*) FROM categories WHERE CategoryName = 'Mirrors'", (1,))
accepted("CRUD", "staff", "Update a collection", [("UPDATE collections SET LaunchYear = 2025 WHERE CollectionID = 1", ())],
         "SELECT LaunchYear FROM collections WHERE CollectionID = 1", (2025,))
accepted("CRUD", "admin", "Delete a category without products", [("DELETE FROM categories WHERE CategoryName = 'Rugs'", ())],
         "SELECT COUNT(*) FROM categories WHERE CategoryName = 'Rugs'", (0,))
accepted("CRUD", "staff", "Create a stock line", [NEW_STOCK], "SELECT Quantity FROM inventory WHERE ProductID = 1 AND ShowroomID = 5", (4,))
accepted("CRUD", "staff", "Update a stock line", [NEW_STOCK, ("UPDATE inventory SET MinQuantity = 9 WHERE ProductID = 1 AND ShowroomID = 5", ())],
         "SELECT MinQuantity FROM inventory WHERE ProductID = 1 AND ShowroomID = 5", (9,))
accepted("CRUD", "staff", "Delete a stock line", [NEW_STOCK, ("DELETE FROM inventory WHERE ProductID = 1 AND ShowroomID = 5", ())],
         "SELECT COUNT(*) FROM inventory WHERE ProductID = 1 AND ShowroomID = 5", (0,))
accepted("CRUD", "staff", "Create a customer", [NEW_CUSTOMER], "SELECT FullName FROM customers WHERE Email = 'test@email.com'", ("Test Client",))
accepted("CRUD", "staff", "Update a customer", [NEW_CUSTOMER, ("UPDATE customers SET City = 'Tunis' WHERE Email = 'test@email.com'", ())],
         "SELECT City FROM customers WHERE Email = 'test@email.com'", ("Tunis",))
accepted("CRUD", "staff", "Delete a customer", [NEW_CUSTOMER, ("DELETE FROM customers WHERE Email = 'test@email.com'", ())],
         "SELECT COUNT(*) FROM customers WHERE Email = 'test@email.com'", (0,))
accepted("CRUD", "staff", "Create an inquiry", [NEW_INQUIRY], "SELECT Status FROM inquiries WHERE InquiryID = 9000", ("New",))
accepted("CRUD", "staff", "Update an inquiry", [NEW_INQUIRY, ("UPDATE inquiries SET Status = 'Closed' WHERE InquiryID = 9000", ())],
         "SELECT Status FROM inquiries WHERE InquiryID = 9000", ("Closed",))
accepted("CRUD", "staff", "Delete an inquiry", [NEW_INQUIRY, ("DELETE FROM inquiries WHERE InquiryID = 9000", ())],
         "SELECT COUNT(*) FROM inquiries WHERE InquiryID = 9000", (0,))
accepted("CRUD", "admin", "Create a showroom", [NEW_SHOWROOM], "SELECT City FROM showrooms WHERE ShowroomName = 'Test Showroom'", ("Gabes",))
accepted("CRUD", "admin", "Update a showroom", [NEW_SHOWROOM, ("UPDATE showrooms SET City = 'Bizerte' WHERE ShowroomName = 'Test Showroom'", ())],
         "SELECT City FROM showrooms WHERE ShowroomName = 'Test Showroom'", ("Bizerte",))
accepted("CRUD", "admin", "Delete a showroom", [NEW_SHOWROOM, ("DELETE FROM showrooms WHERE ShowroomName = 'Test Showroom'", ())],
         "SELECT COUNT(*) FROM showrooms WHERE ShowroomName = 'Test Showroom'", (0,))
accepted("CRUD", "admin", "Create a user", [NEW_USER], "SELECT IsActive FROM users WHERE Email = 'test@showroom.tn'", (1,))
accepted("CRUD", "admin", "Update a user", [NEW_USER, ("UPDATE users SET RoleID = 1 WHERE Email = 'test@showroom.tn'", ())],
         "SELECT RoleID FROM users WHERE Email = 'test@showroom.tn'", (1,))
accepted("CRUD", "admin", "Delete a user", [NEW_USER, ("DELETE FROM users WHERE Email = 'test@showroom.tn'", ())],
         "SELECT COUNT(*) FROM users WHERE Email = 'test@showroom.tn'", (0,))

INSERT_PRODUCT = "INSERT INTO products (SKU, ProductName, Price, CategoryID, RoomTypeID) VALUES (%s, %s, %s, %s, %s)"
rejected("Constraints", "admin", "NOT NULL: product without name", 1048, INSERT_PRODUCT, ("TST-0001", None, 100, 1, 1))
rejected("Constraints", "admin", "UNIQUE: SKU used twice", 1062, INSERT_PRODUCT, ("SOF-0001", "Copy", 100, 1, 1))
rejected("Constraints", "admin", "CHECK: SKU with 3 characters", 3819, INSERT_PRODUCT, ("SOF", "Short", 100, 1, 1))
rejected("Constraints", "admin", "CHECK: negative price", 3819, INSERT_PRODUCT, ("TST-0001", "Negative", -5, 1, 1))
rejected("Constraints", "admin", "Domain: price is a text", 1366, INSERT_PRODUCT, ("TST-0001", "Text", "cheap", 1, 1))
rejected("Constraints", "admin", "FOREIGN KEY: category does not exist", 1452, INSERT_PRODUCT, ("TST-0001", "No category", 100, 999, 1))
rejected("Constraints", "admin", "FOREIGN KEY: delete a category with products", 1451, "DELETE FROM categories WHERE CategoryID = 1")
rejected("Constraints", "admin", "FOREIGN KEY: delete a customer with inquiries", 1451, "DELETE FROM customers WHERE CustomerID = 1")
rejected("Constraints", "admin", "FOREIGN KEY: delete a requested product", 1451, "DELETE FROM products WHERE ProductID = 1")
rejected("Constraints", "admin", "CHECK: negative stock", 3819, "UPDATE inventory SET Quantity = -1 WHERE ProductID = 1 AND ShowroomID = 1")
rejected("Constraints", "admin", "PRIMARY KEY: same product and showroom twice", 1062, "INSERT INTO inventory (ProductID, ShowroomID, Quantity) VALUES (1, 1, 5)")
rejected("Constraints", "admin", "UNIQUE: second specification for a product (1:1)", 1062,
         "INSERT INTO product_specifications (ProductID, Material, Color, WidthCm, DepthCm, HeightCm) VALUES (1, 'Oak', 'Red', 1, 1, 1)")
rejected("Constraints", "admin", "UNIQUE: customer email used twice", 1062,
         "INSERT INTO customers (FullName, Email, Phone) VALUES ('Copy', 'sami.gharbi@email.com', '20000000')")
rejected("Constraints", "admin", "CHECK: phone with 5 digits", 3819, "INSERT INTO customers (FullName, Email, Phone) VALUES ('A', 'a@email.com', '12345')")
rejected("Constraints", "admin", "CHECK: email without @", 3819, "INSERT INTO customers (FullName, Email, Phone) VALUES ('A', 'email.com', '12345678')")
rejected("Constraints", "admin", "CHECK: unknown status", 3819, "UPDATE inquiries SET Status = 'Lost' WHERE InquiryID = 1")
rejected("Constraints", "admin", "CHECK: visit without date", 3819,
         "INSERT INTO inquiries (InquiryType, Message, CustomerID, ShowroomID) VALUES ('Visit', 'Hello', 1, 1)")
rejected("Triggers", "admin", "Visit date in the past", 1644,
         "INSERT INTO inquiries (InquiryType, Message, VisitDate, CustomerID, ShowroomID) VALUES ('Visit', 'Hello', '2020-01-01', 1, 1)")
accepted("Constraints", "admin", "DEFAULT: customer without city", [("INSERT INTO customers (FullName, Email, Phone) VALUES ('A', 'a@email.com', '12345678')", ())],
         "SELECT City FROM customers WHERE Email = 'a@email.com'", ("Sousse",))
accepted("Constraints", "admin", "CASCADE: delete a product also deletes its stock", [("DELETE FROM products WHERE ProductID = 3", ())],
         "SELECT COUNT(*) FROM inventory WHERE ProductID = 3", (0,))
accepted("Constraints", "admin", "SET NULL: delete a user keeps the inquiries", [("DELETE FROM users WHERE UserID = 2", ())],
         "SELECT UserID FROM inquiries WHERE InquiryID = 2", (None,))
accepted("Triggers", "admin", "Price change is written with the old and new price",
         [("UPDATE products SET Price = 999 WHERE ProductID = 1", ())],
         "SELECT Details FROM audit_logs ORDER BY LogID DESC LIMIT 1", ("SOF-0001 price 1890.000 -> 999.000, active 1 -> 1",))

for view in ["ProductCatalog", "AvailableProducts", "LowStockItems", "CustomerInquirySummary", "InquiryDetails", "StockValue", "UsersPublic"]:
    total = value(f"SELECT COUNT(*) FROM {view}")
    save("Views", "admin", f"SELECT on {view}", "at least 1 row", f"{total} rows", total > 0)

low = value("SELECT COUNT(*) FROM inventory WHERE Quantity <= MinQuantity")
save("Views", "admin", "LowStockItems gives the same number as the table", str(low), str(value("SELECT COUNT(*) FROM LowStockItems")),
     low == value("SELECT COUNT(*) FROM LowStockItems"))


def procedure(description, account, name, params, query, expected):
    try:
        call(account, name, params)
        found = value(query)
        save("Procedures", account, description, str(expected), str(found), found == expected)
    except Error as error:
        save("Procedures", account, description, str(expected), f"{error.errno} {error.msg}", False)


def procedure_rejected(description, account, name, params, code, query, expected):
    try:
        call(account, name, params)
        save("Procedures", account, description, f"error {code}", "accepted", False)
    except Error as error:
        found = value(query)
        save("Procedures", account, description, f"error {code}, nothing saved", f"{error.errno} {error.msg}", error.errno == code and found == expected)


save("Procedures", "staff", "GetProductsDetails()", "15 rows", f"{len(call('staff', 'GetProductsDetails', ()))} rows",
     len(call("staff", "GetProductsDetails", ())) == value("SELECT COUNT(*) FROM products WHERE IsActive = 1"))
rows = call("staff", "GetProductsInPriceRange", (150, 600))
save("Procedures", "staff", "GetProductsInPriceRange(150, 600)", "prices between 150 and 600", f"{len(rows)} rows",
     len(rows) > 0 and all(150 <= row[4] <= 600 for row in rows))

first_log = value("SELECT COALESCE(MAX(LogID), 0) FROM audit_logs")
GOOD = ("TST-0002", "Test Bench", "Test", 250, 3, None, 1, "Oak", "Brown", 120, 40, 45, 1, 6)
BAD = ("TST-0003", "Bad Bench", "Test", 250, 3, None, 1, "Oak", "Brown", 0, 40, 45, 1, 6)
procedure("AddProduct writes product, specification and stock", "staff", "AddProduct", GOOD,
          """SELECT COUNT(*) FROM products AS p INNER JOIN product_specifications AS s ON p.ProductID = s.ProductID
          INNER JOIN inventory AS i ON p.ProductID = i.ProductID WHERE p.SKU = 'TST-0002' AND i.Quantity = 6""", 1)
procedure_rejected("AddProduct with width 0 is cancelled completely (ROLLBACK)", "staff", "AddProduct", BAD, 3819,
                   "SELECT COUNT(*) FROM products WHERE SKU = 'TST-0003'", 0)
new_id = value("SELECT ProductID FROM products WHERE SKU = 'TST-0002'")
stock = f"SELECT Quantity FROM inventory WHERE ProductID = {new_id} AND ShowroomID = "
procedure("UpdateStock adds 4 units", "staff", "UpdateStock", (new_id, 1, 4), stock + "1", 10)
procedure("UpdateStock creates a missing stock line", "staff", "UpdateStock", (new_id, 3, 2), stock + "3", 2)
procedure_rejected("UpdateStock refuses to go below 0", "staff", "UpdateStock", (new_id, 1, -50), 1644, stock + "1", 10)
procedure("TransferStock moves 3 units to another showroom", "staff", "TransferStock", (new_id, 1, 2, 3), stock + "2", 3)
save("Procedures", "staff", "TransferStock removes them from the first showroom", "7", str(value(stock + "1")), value(stock + "1") == 7)
procedure_rejected("TransferStock refuses more than the stock", "staff", "TransferStock", (new_id, 1, 2, 500), 1644, stock + "1", 7)
procedure("RegisterInquiry saves the request and the product price", "staff", "RegisterInquiry", (1, 1, "Quote", "Procedure test", None, new_id, 2),
          "SELECT COUNT(*) FROM inquiry_items AS t INNER JOIN inquiries AS i ON t.InquiryID = i.InquiryID WHERE i.Message = 'Procedure test' AND t.QuotedPrice = 250", 1)
procedure("SubmitRequest creates the customer and the request", "customer", "SubmitRequest",
          ("Visitor Test", "visitor.test@email.com", "20000000", "Sousse", 1, "Inquiry", "Visitor test", None, new_id, 1),
          "SELECT COUNT(*) FROM inquiries AS i INNER JOIN customers AS c ON i.CustomerID = c.CustomerID WHERE c.Email = 'visitor.test@email.com'", 1)
procedure("SubmitRequest reuses the customer who already exists", "customer", "SubmitRequest",
          ("Visitor Test", "visitor.test@email.com", "20000000", "Sousse", 1, "Inquiry", "Visitor test", None, None, 1),
          "SELECT COUNT(*) FROM customers WHERE Email = 'visitor.test@email.com'", 1)
procedure_rejected("SubmitRequest with a bad phone creates nothing", "customer", "SubmitRequest",
                   ("Bad Visitor", "bad.visitor@email.com", "12", "Sousse", 1, "Inquiry", "Bad", None, None, 1), 3819,
                   "SELECT COUNT(*) FROM customers WHERE Email = 'bad.visitor@email.com'", 0)

write("DELETE FROM inquiries WHERE Message IN ('Procedure test', 'Visitor test')")
write("DELETE FROM customers WHERE Email = 'visitor.test@email.com'")
write("UPDATE products SET Price = 260 WHERE ProductID = %s", (new_id,))
write("DELETE FROM products WHERE ProductID = %s", (new_id,))

for name in ["products", "inventory", "inquiries"]:
    for action in ["INSERT", "UPDATE", "DELETE"]:
        if name == "inquiries" and action == "UPDATE":
            write("UPDATE inquiries SET Status = 'In Progress' WHERE InquiryID = 8")
            write("UPDATE inquiries SET Status = 'New' WHERE InquiryID = 8")
        if name == "inventory" and action == "DELETE":
            write("INSERT INTO inventory (ProductID, ShowroomID, Quantity) VALUES (1, 5, 1)")
            write("DELETE FROM inventory WHERE ProductID = 1 AND ShowroomID = 5")
        total = value("SELECT COUNT(*) FROM audit_logs WHERE LogID > %s AND TableName = %s AND ActionType = %s", (first_log, name, action))
        save("Triggers", "admin", f"{action} on {name} writes a log", "at least 1 log", f"{total} logs", total > 0)
write("DELETE FROM audit_logs WHERE LogID > %s", (first_log,))

rejected("Permissions", "staff", "Staff reads the password hashes", 1142, "SELECT PasswordHash FROM users")
rejected("Permissions", "staff", "Staff deletes a category", 1142, "DELETE FROM categories WHERE CategoryID = 7")
rejected("Permissions", "staff", "Staff adds a showroom", 1142, "INSERT INTO showrooms (ShowroomName) VALUES ('X')")
rejected("Permissions", "staff", "Staff reads the audit log", 1142, "SELECT * FROM audit_logs")
rejected("Permissions", "staff", "Staff drops a table", 1142, "DROP TABLE products")
rejected("Permissions", "customer", "Customer reads the customers table", 1142, "SELECT * FROM customers")
rejected("Permissions", "customer", "Customer changes a price", 1142, "UPDATE products SET Price = 1")
rejected("Permissions", "customer", "Customer calls UpdateStock", 1370, "CALL UpdateStock(1, 1, 100)")
rejected("Permissions", "login", "Login account reads the products", 1142, "SELECT * FROM products")
accepted("Permissions", "customer", "Customer reads the catalog", [("SELECT * FROM ProductCatalog", ())])
accepted("Permissions", "staff", "Staff reads UsersPublic (no password)", [("SELECT * FROM UsersPublic", ())])

hidden = value("SELECT COUNT(*) FROM products WHERE ProductName LIKE %s", ("' OR '1'='1",))
save("Security", "admin", "SQL injection text is treated as simple text", "0", str(hidden), hidden == 0)
stored = value("SELECT PasswordHash FROM users WHERE UserID = 1")
save("Security", "login", "Good password accepted", "True", str(check_password("Admin123!", stored)), check_password("Admin123!", stored))
save("Security", "login", "Wrong password refused", "False", str(check_password("admin", stored)), not check_password("admin", stored))
save("Security", "login", "Same password gives two different hashes (salt)", "different", "different", hash_password("a") != hash_password("a"))

passed = sum(1 for row in results if row[5] == "PASS")
lines = ["# Test results", "", f"MySQL {value('SELECT VERSION()')} - {passed} / {len(results)} tests passed", ""]
group = None
for number, row in enumerate(results, 1):
    if row[0] != group:
        group = row[0]
        lines += ["", f"## {group}", "", "| No | Account | Test | Expected | Result | Status |", "|---|---|---|---|---|---|"]
    cells = [str(number), *[text.replace("|", "/").replace("\n", " ") for text in row[1:]]]
    lines.append("| " + " | ".join(cells) + " |")
Path(__file__).with_name("test_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

for row in results:
    if row[5] == "FAIL":
        print(row)
print(f"{passed} / {len(results)} tests passed")

# Design rationale and normalization

## Main choices

- **MySQL 8**: CHECK constraints are really applied since version 8.0.16, and roles exist since 8.0.
- **AUTO_INCREMENT keys**: an ID is short, unique and never changes. SKU and email are candidate keys, so they are UNIQUE (alternate keys).
- **DECIMAL(10,3) for prices**: exact values, and the Tunisian dinar has 3 decimals. FLOAT is only used for the weight, which is approximate.
- **CHAR(8) for SKU and phone**: the length is always 8. A phone is a text because we never calculate with it.
- **One table for inquiries, quotes and visits**: the three requests have the same columns. InquiryType says which one it is, and a CHECK makes the visit date required for a visit.
- **IsActive on products and users**: an old product stays in the history of the requests without being shown in the catalog.
- **QuotedPrice in inquiry_items**: it is the price promised to the customer that day. It is not a copy of products.Price because the price of the product can change later.

## Normalization

We start from one big table, as it could be in a spreadsheet:

| InquiryID | Customer | CustomerCity | Showroom | ShowroomPhone | SKUs | Products | Categories | Quantities |
|---|---|---|---|---|---|---|---|---|
| 2 | Sami Gharbi | Sousse | Sousse Centre | 73200100 | TAB-0001, CHR-0001 | Dining Table, Chair | Tables, Chairs | 1, 6 |

### 1NF: one value per cell

The cells SKUs, Products, Categories and Quantities contain several values. We write one row per product. The key becomes composite: (InquiryID, SKU).

### 2NF: no partial dependency

With the key (InquiryID, SKU):

- Customer and Showroom depend only on **InquiryID**, so they go to **inquiries**.
- ProductName, Price and Category depend only on **SKU**, so they go to **products**.
- Quantity and QuotedPrice depend on the **complete key**, so they stay in **inquiry_items**.

`inventory` follows the same rule: Quantity and MinQuantity depend on the product **and** the showroom.

### 3NF: no transitive dependency

- InquiryID -> CustomerID -> CustomerCity: the customer data goes to **customers**.
- InquiryID -> ShowroomID -> ShowroomPhone: the showroom data goes to **showrooms**.
- ProductID -> CategoryID -> CategoryName: the categories go to **categories**. The same for **collections** and **room_types**.
- UserID -> RoleID -> RoleName: the roles go to **roles**.

In every table, each non-key column depends on the key, on the whole key, and only on the key. The schema is in 3NF.

Calculated values (total stock, quote total, stock value) are not stored. The views calculate them.

## Data integrity

| Rule | Where |
|---|---|
| Required fields | NOT NULL |
| No duplicate SKU, email or name | UNIQUE |
| Price, stock, phone, email, status and type are valid | CHECK |
| No link to a missing record | FOREIGN KEY |
| A visit cannot be in the past | BEFORE INSERT trigger, because CHECK does not accept CURRENT_DATE |
| Stock never goes below 0 | CHECK and the UpdateStock procedure |
| Several writes succeed or fail together | Transactions in the procedures |

## Performance

MySQL creates an index for each primary key, unique column and foreign key. We added indexes on the columns used for searching and sorting: product name, price, customer name, status with date of the inquiries, table with date of the logs.

## Security

- 3 MySQL roles: admin, staff, customer. The interface connects with the account of the person, so MySQL itself refuses a forbidden operation.
- A separate account for the login page can only read users and roles.
- Passwords are stored as a salted PBKDF2 hash.
- Every query with user input is parameterized.

## Scalability

- A new showroom is one new row, no change in the tables.
- To add orders later, create `orders` (linked to customers and showrooms) and `order_items` (linked to products), like inquiries and inquiry_items.

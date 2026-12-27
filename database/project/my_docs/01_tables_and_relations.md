# The tables and the relations

## The idea in one sentence

A **customer** sends an **inquiry** to a **showroom** about one or more **products**; a **user** (employee) answers; the **inventory** says how many units each showroom has; **audit_logs** remembers every change.

## The three types of relations

| Type | Meaning | How we build it | In our project |
|---|---|---|---|
| 1:1 | One A has one B | FK + **UNIQUE** | products and product_specifications |
| 1:N | One A has many B | FK on the **many** side | categories and products |
| M:N | Many A with many B | **Junction table** with 2 FK = composite PK | products and showrooms (inventory), inquiries and products (inquiry_items) |

**How a foreign key works:** products.CategoryID = 1 means "look at the row 1 in categories". When we insert CategoryID = 999, MySQL searches 999 in categories, does not find it, and refuses (error 1452). When we delete category 1, MySQL sees that products still use it, and refuses (error 1451).

## Table by table

### roles
Names of the app roles: Admin, Staff. It is a separate table because RoleName depends on RoleID, not on the user (3NF).

### showrooms
The shops. `Phone CHAR(8)` with `CHAR_LENGTH(Phone)=8`, like the lab with the contact table. OpeningDate was added after with ALTER TABLE.

### users
The employees who log in.
- **RoleID** (NOT NULL): each user has one role, one role has many users. 1:N
- **ShowroomID** (can be NULL): one showroom has many employees. The admin works for all the showrooms, so NULL.
- **PasswordHash**: never the real password. See the Python document.

### customers
The clients. They do not log in, so they are not in users. Email is UNIQUE: it is how we recognize a customer who comes back.

### categories, collections, room_types
Three small lists. Without them, we would write "Sofas" as a text in every product, and one mistake ("Sofa") would break the filters. Now we write it once. Each one is 1:N with products.
- CollectionID can be NULL: a product can have no collection.
- CategoryID and RoomTypeID are NOT NULL.

### products
The center of the database.
- **SKU**: the code of the product in the shop, 3 letters, a dash, 4 digits. UNIQUE. It is a **candidate key** that we did not choose, so an **alternate key**.
- **IsActive**: 1 = shown in the catalog, 0 = old product. We cannot delete a product that a customer asked for, so we make it inactive.

### product_specifications (1:1)
Material, color, dimensions. One product has one specification. The **UNIQUE** on ProductID makes it 1:1. Without UNIQUE it would be 1:N.
*Why not in products?* The catalog list does not need the dimensions, and products stays light. We could also put them in products: it would still be 3NF.

### product_images
Only the name of the file and a text (metadata), as the specification asks. One product has many images. 1:N

### inventory (junction of products and showrooms)
One product is in many showrooms, one showroom has many products: M:N. The key is **(ProductID, ShowroomID)**: the same product cannot be twice in the same showroom.
*Quantity is not in products* because the quantity depends on the product **and** the showroom. This is 2NF.

### inquiries
The requests. InquiryType = Inquiry, Quote or Visit. Three FK:
- CustomerID: who asks
- ShowroomID: which showroom
- UserID: which employee answers. NULL at the beginning because nobody took it yet.

`CHECK (InquiryType <> 'Visit' OR VisitDate IS NOT NULL)` reads like this: "it is not a visit, or there is a date".

### inquiry_items (junction of inquiries and products)
One request can contain many products and one product can be in many requests. M:N
**QuotedPrice** is the price promised to this customer. In request 2 the chair is 175 and not 185: a discount. This is why we do not read it from products.

### audit_logs
The history, written only by the triggers.
- TableName + RecordID say which row changed. RecordID is **not** a foreign key because it can point to 3 different tables, and because the row can be deleted while the log must stay.
- UserID is the app user, DbUser is the MySQL account.

## What happens when we delete

| Rule | Used for | Why |
|---|---|---|
| Refused (default, RESTRICT) | category with products, customer with inquiries, product in a request | We would lose important information |
| ON DELETE CASCADE | product: its specification, images, stock. Inquiry: its items | The child has no meaning without the parent |
| ON DELETE SET NULL | user: the inquiries and logs | The employee leaves, but the history stays |

Attention: a CASCADE does not start the triggers of the child table. When we delete a product, there is one log for the product and no log for its stock lines.

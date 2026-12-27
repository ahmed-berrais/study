# Relational schema

Primary keys are <u>underlined</u>. Foreign keys start with #.

- **roles** (<u>RoleID</u>, RoleName)
- **showrooms** (<u>ShowroomID</u>, ShowroomName, Address, City, Phone, Email, OpeningDate)
- **users** (<u>UserID</u>, FullName, Email, PasswordHash, IsActive, #RoleID, #ShowroomID)
- **customers** (<u>CustomerID</u>, FullName, Email, Phone, City, CreatedAt)
- **categories** (<u>CategoryID</u>, CategoryName, Description)
- **collections** (<u>CollectionID</u>, CollectionName, LaunchYear)
- **room_types** (<u>RoomTypeID</u>, RoomName)
- **products** (<u>ProductID</u>, SKU, ProductName, Description, Price, #CategoryID, #CollectionID, #RoomTypeID, IsActive)
- **product_specifications** (<u>SpecID</u>, Material, Color, WidthCm, DepthCm, HeightCm, WeightKg, #ProductID)
- **product_images** (<u>ImageID</u>, FileName, AltText, #ProductID)
- **inventory** (<u>#ProductID, #ShowroomID</u>, Quantity, MinQuantity, LastUpdate)
- **inquiries** (<u>InquiryID</u>, InquiryType, Status, Message, VisitDate, CreatedAt, #CustomerID, #ShowroomID, #UserID)
- **inquiry_items** (<u>#InquiryID, #ProductID</u>, Quantity, QuotedPrice)
- **audit_logs** (<u>LogID</u>, TableName, ActionType, RecordID, Details, LoggedAt, #UserID, DbUser)

## Relationships

| Parent | Child | Type | Foreign key | When the parent is deleted |
|---|---|---|---|---|
| roles | users | 1:N | users.RoleID | Refused |
| showrooms | users | 1:N | users.ShowroomID | Refused |
| categories | products | 1:N | products.CategoryID | Refused |
| collections | products | 1:N | products.CollectionID | Refused |
| room_types | products | 1:N | products.RoomTypeID | Refused |
| products | product_specifications | 1:1 | product_specifications.ProductID (UNIQUE) | CASCADE |
| products | product_images | 1:N | product_images.ProductID | CASCADE |
| products | inventory | 1:N | inventory.ProductID | CASCADE |
| showrooms | inventory | 1:N | inventory.ShowroomID | Refused |
| customers | inquiries | 1:N | inquiries.CustomerID | Refused |
| showrooms | inquiries | 1:N | inquiries.ShowroomID | Refused |
| users | inquiries | 1:N | inquiries.UserID | SET NULL |
| inquiries | inquiry_items | 1:N | inquiry_items.InquiryID | CASCADE |
| products | inquiry_items | 1:N | inquiry_items.ProductID | Refused |
| users | audit_logs | 1:N | audit_logs.UserID | SET NULL |

The two many-to-many relationships are broken into 1:N relationships with a junction table:

- products M:N showrooms, with **inventory**
- inquiries M:N products, with **inquiry_items**

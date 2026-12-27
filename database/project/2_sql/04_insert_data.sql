USE showroom_meuble;

INSERT INTO roles (RoleName) VALUES
('Admin'),
('Staff');

INSERT INTO showrooms (ShowroomName, Address, City, Phone, Email, OpeningDate) VALUES
('Showroom Sousse Centre', '12 Avenue Habib Bourguiba', 'Sousse', '73200100', 'sousse@showroom.tn', '2015-03-14'),
('Showroom Tunis Centre', '45 Avenue de la Liberte', 'Tunis', '71300200', 'tunis@showroom.tn', '2012-09-01'),
('Showroom Tunis Lac', '8 Rue du Lac Biwa', 'Tunis', '71300300', 'lac@showroom.tn', '2019-05-20'),
('Showroom Sfax', '101 Route de Gremda', 'Sfax', '74400400', 'sfax@showroom.tn', '2018-11-10'),
('Showroom Nabeul', '3 Avenue Farhat Hached', 'Nabeul', '72500500', 'nabeul@showroom.tn', '2026-12-01');

INSERT INTO users (FullName, Email, PasswordHash, RoleID, ShowroomID) VALUES
('Leila Ben Amor', 'admin@showroom.tn', '8e21caef669f4556576a5aebc0a5d07e$3431625a88b45a11b79d43e264c797a9c9b8b3626724b045d6fdfa7837b639fb', 1, NULL),
('Karim Jaziri', 'karim@showroom.tn', 'e75d4042b55342cf8c259470f2ff140e$da78edb093dd476bfebae8747a1fab48d118d313a92afeb2d60dc8bfd1b9c28f', 2, 1),
('Nour Haddad', 'nour@showroom.tn', '1c6e5c52a7a66c36d8ba3e2312dff969$b8c6832b6ae0b6523018d1d2fdb5611a3c83345c6d85078582d4f1545d5d7015', 2, 2),
('Walid Chebbi', 'walid@showroom.tn', 'eaff6bd9b3d536e8173429596c4a6e77$782993e99b1445d0f404c5fb0428236ee9d5b521788dd4e19b5880d9e3075153', 2, 4),
('Salma Gharbi', 'salma@showroom.tn', '27fb162de96c008694968d8fe82908d2$2a19a9058560d9fafdae831c01354dfe257dc54eda424703d643b8c09899f457', 2, 3);

INSERT INTO customers (FullName, Email, Phone, City, CreatedAt) VALUES
('Ines Baccouche', 'ines.baccouche@email.com', '20111222', 'Tunis', '2026-09-12 10:15:00'),
('Farah Mansour', 'farah.mansour@email.com', '22333444', 'Sousse', '2026-09-20 16:40:00'),
('Oumayma Trabelsi', 'oumayma.trabelsi@email.com', '55666777', 'Sfax', '2026-10-02 11:05:00'),
('Sami Gharbi', 'sami.gharbi@email.com', '98123456', 'Sousse', '2026-10-08 09:30:00'),
('Hana Mejdi', 'hana.mejdi@email.com', '27456789', 'Tunis', '2026-10-21 14:20:00'),
('Omar Ferjani', 'omar.ferjani@email.com', '50987654', 'Monastir', '2026-11-03 17:55:00'),
('Rym Khelifi', 'rym.khelifi@email.com', '24681357', 'Nabeul', '2026-11-11 12:00:00'),
('Slim Ayari', 'slim.ayari@email.com', '99112233', 'Tunis', '2026-11-19 10:45:00'),
('Mouna Kefi', 'mouna.kefi@email.com', '21436587', 'Sfax', '2026-12-01 15:10:00');

INSERT INTO customers (FullName, Email, Phone, City) VALUES
('Nabil Hamdi', 'nabil.hamdi@email.com', '53214789', DEFAULT);

INSERT INTO categories (CategoryName, Description) VALUES
('Sofas', 'Sofas and corner sofas'),
('Tables', 'Dining tables, coffee tables and desks'),
('Chairs', 'Chairs, stools and armchairs'),
('Beds', 'Beds and bed frames'),
('Storage', 'Wardrobes, bookcases and sideboards'),
('Lighting', 'Floor lamps and ceiling lamps'),
('Rugs', 'Rugs and carpets');

INSERT INTO collections (CollectionName, LaunchYear) VALUES
('Carthage', 2022),
('Medina', 2023),
('Jasmin', 2024),
('Sahara', 2026),
('Olivier', 2026);

INSERT INTO room_types (RoomName) VALUES
('Living Room'),
('Dining Room'),
('Bedroom'),
('Office'),
('Garden');

INSERT INTO products (SKU, ProductName, Description, Price, CategoryID, CollectionID, RoomTypeID, IsActive) VALUES
('SOF-0001', 'Sofa Carthage 3 seats', 'Three seat fabric sofa with wooden legs', 1890.000, 1, 1, 1, 1),
('SOF-0002', 'Corner Sofa Medina', 'Large corner sofa with storage box', 3250.500, 1, 2, 1, 1),
('SOF-0003', 'Sofa Bed Jasmin', 'Two seat sofa that opens into a bed', 1590.000, 1, 3, 1, 1),
('TAB-0001', 'Dining Table Carthage', 'Solid oak table for 6 people', 1450.000, 2, 1, 2, 1),
('TAB-0002', 'Coffee Table Sahara', 'Low round table with metal base', 420.000, 2, 4, 1, 1),
('TAB-0003', 'Office Desk Jasmin', 'Desk with two drawers', 690.900, 2, 3, 4, 1),
('CHR-0001', 'Chair Carthage', 'Dining chair in solid oak', 185.000, 3, 1, 2, 1),
('CHR-0002', 'Armchair Medina', 'Velvet armchair', 790.000, 3, 2, 1, 1),
('CHR-0003', 'Office Chair Pro', 'Adjustable chair with wheels', 420.000, 3, NULL, 4, 1),
('BED-0001', 'Bed Jasmin 160', 'Double bed 160 x 200 with headboard', 1290.000, 4, 3, 3, 1),
('BED-0002', 'Bed Sahara 180', 'King size bed in walnut', 2150.750, 4, 4, 3, 1),
('STO-0001', 'Wardrobe Medina 3 doors', 'Wardrobe with mirror', 1780.000, 5, 2, 3, 1),
('STO-0002', 'Bookcase Carthage', 'Five shelf bookcase', 560.000, 5, 1, 4, 1),
('LIG-0001', 'Floor Lamp Sahara', 'Floor lamp with linen shade', 210.500, 6, 4, 1, 1),
('LIG-0002', 'Ceiling Lamp Medina', 'Handmade brass ceiling lamp', 340.000, 6, 2, 2, 1),
('CHR-0004', 'Garden Chair Classic', 'Old garden model, no longer sold', 95.000, 3, NULL, 5, 0);

INSERT INTO product_specifications (ProductID, Material, Color, WidthCm, DepthCm, HeightCm, WeightKg) VALUES
(1, 'Fabric', 'Beige', 220, 95, 85, 62.5),
(2, 'Fabric', 'Grey', 290, 180, 88, 110),
(3, 'Fabric', 'Blue', 170, 92, 86, 58),
(4, 'Oak', 'Natural', 180, 90, 76, 48.5),
(5, 'Metal', 'Black', 80, 80, 40, 14),
(6, 'Pine', 'White', 120, 60, 75, 26),
(7, 'Oak', 'Natural', 45, 50, 90, 6.2),
(8, 'Velvet', 'Green', 78, 80, 82, 21),
(9, 'Mesh', 'Black', 62, 62, 110, 13.5),
(10, 'Pine', 'White', 168, 210, 105, 55),
(11, 'Walnut', 'Brown', 190, 212, 110, 74),
(12, 'Pine', 'White', 150, 60, 210, 96),
(13, 'Oak', 'Natural', 90, 32, 190, 34),
(14, 'Linen', 'Beige', 40, 40, 160, 5),
(15, 'Brass', 'Gold', 45, 45, 60, 3.8),
(16, 'Plastic', 'White', 55, 55, 85, 3.1);

INSERT INTO product_images (FileName, AltText, ProductID) VALUES
('sof-0001-front.jpg', 'Sofa Carthage front view', 1),
('sof-0001-side.jpg', 'Sofa Carthage side view', 1),
('sof-0002-front.jpg', 'Corner Sofa Medina front view', 2),
('tab-0001-top.jpg', 'Dining Table Carthage top view', 4),
('chr-0002-front.jpg', 'Armchair Medina front view', 8),
('bed-0001-front.jpg', 'Bed Jasmin front view', 10),
('sto-0001-open.jpg', 'Wardrobe Medina with open doors', 12),
('lig-0002-lit.jpg', 'Ceiling Lamp Medina switched on', 15);

INSERT INTO inventory (ProductID, ShowroomID, Quantity, MinQuantity) VALUES
(1, 1, 8, 3), (1, 2, 5, 3), (1, 4, 2, 3),
(2, 1, 2, 2), (2, 3, 4, 2),
(3, 2, 6, 3), (3, 4, 1, 3),
(4, 1, 4, 2), (4, 2, 3, 2),
(5, 1, 12, 5), (5, 3, 7, 5),
(6, 2, 9, 3), (6, 4, 5, 3),
(7, 1, 30, 10), (7, 2, 8, 10), (7, 4, 24, 10),
(8, 3, 3, 2), (8, 1, 0, 2),
(9, 2, 15, 5),
(10, 1, 5, 2), (10, 4, 4, 2),
(11, 2, 2, 2), (11, 3, 0, 1),
(12, 1, 3, 2), (12, 2, 4, 2),
(13, 4, 6, 3),
(14, 1, 18, 5), (14, 3, 4, 5),
(15, 2, 0, 2);

INSERT INTO inquiries (InquiryType, Status, Message, VisitDate, CreatedAt, CustomerID, ShowroomID, UserID) VALUES
('Inquiry', 'Closed', 'Is the sofa available in another color?', NULL, '2026-10-05 09:12:00', 1, 2, 3),
('Quote', 'Closed', 'I need a price for a table and 6 chairs', NULL, '2026-10-10 11:30:00', 4, 1, 2),
('Visit', 'Closed', 'I want to see the beds before buying', '2026-10-24', '2026-10-18 15:45:00', 3, 4, 4),
('Quote', 'In Progress', 'Quote for the furniture of a small office', NULL, '2026-11-04 10:00:00', 5, 2, 3),
('Inquiry', 'Cancelled', 'Do you deliver to Monastir?', NULL, '2026-11-09 18:20:00', 6, 1, 2),
('Visit', 'Closed', 'Visit for a complete living room', '2026-11-21', '2026-11-15 13:05:00', 2, 1, 2),
('Quote', 'In Progress', 'Price for a corner sofa and a coffee table', NULL, '2026-11-25 16:50:00', 8, 3, 5),
('Inquiry', 'New', 'What is the warranty of the office chair?', NULL, '2026-12-03 09:40:00', 5, 2, NULL),
('Visit', 'New', 'I would like to visit on Saturday', '2027-01-09', '2026-12-10 12:15:00', 1, 3, NULL),
('Quote', 'New', 'Bedroom for a new apartment', NULL, '2026-12-14 17:25:00', 2, 1, NULL),
('Inquiry', 'New', 'When does the ceiling lamp come back in stock?', NULL, '2026-12-18 08:55:00', 7, 2, NULL);

INSERT INTO inquiry_items (InquiryID, ProductID, Quantity, QuotedPrice) VALUES
(1, 1, 1, NULL),
(2, 4, 1, 1450.000),
(2, 7, 6, 175.000),
(3, 10, 1, NULL),
(3, 11, 1, NULL),
(4, 6, 4, 670.000),
(4, 9, 4, 400.000),
(4, 13, 2, 560.000),
(6, 1, 1, NULL),
(6, 5, 1, NULL),
(7, 2, 1, 3250.500),
(7, 5, 1, 420.000),
(8, 9, 1, NULL),
(9, 8, 2, NULL),
(10, 10, 1, 1290.000),
(10, 12, 1, 1780.000),
(11, 15, 2, NULL);

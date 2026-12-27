DROP DATABASE IF EXISTS showroom_meuble;
CREATE DATABASE showroom_meuble CHARACTER SET utf8mb4;
USE showroom_meuble;

CREATE TABLE roles(
    RoleID INT AUTO_INCREMENT PRIMARY KEY,
    RoleName VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE showrooms(
    ShowroomID INT AUTO_INCREMENT PRIMARY KEY,
    ShowroomName VARCHAR(100) NOT NULL UNIQUE,
    Address VARCHAR(150) NOT NULL,
    City VARCHAR(50) NOT NULL,
    Phone CHAR(8) NOT NULL,
    Email VARCHAR(100) NOT NULL,
    CONSTRAINT CHCK_showroom_phone CHECK (CHAR_LENGTH(Phone)=8),
    CONSTRAINT CHCK_showroom_email CHECK (Email LIKE '%_@_%._%')
);

CREATE TABLE users(
    UserID INT AUTO_INCREMENT PRIMARY KEY,
    FullName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) NOT NULL UNIQUE,
    PasswordHash VARCHAR(255) NOT NULL,
    IsActive TINYINT NOT NULL DEFAULT 1,
    RoleID INT NOT NULL,
    ShowroomID INT,
    FOREIGN KEY (RoleID) REFERENCES roles(RoleID),
    FOREIGN KEY (ShowroomID) REFERENCES showrooms(ShowroomID),
    CONSTRAINT CHCK_user_email CHECK (Email LIKE '%_@_%._%'),
    CONSTRAINT CHCK_user_active CHECK (IsActive IN (0,1))
);

CREATE TABLE customers(
    CustomerID INT AUTO_INCREMENT PRIMARY KEY,
    FullName VARCHAR(50),
    Email VARCHAR(100) NOT NULL UNIQUE,
    Phone CHAR(8) NOT NULL,
    City VARCHAR(50) NOT NULL DEFAULT 'Tunis',
    CreatedAt DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT CHCK_customer_phone CHECK (CHAR_LENGTH(Phone)=8),
    CONSTRAINT CHCK_customer_email CHECK (Email LIKE '%_@_%._%')
);

CREATE TABLE categories(
    CategoryID INT AUTO_INCREMENT PRIMARY KEY,
    CategoryName VARCHAR(50) NOT NULL UNIQUE,
    Description VARCHAR(255)
);

CREATE TABLE collections(
    CollectionID INT AUTO_INCREMENT PRIMARY KEY,
    CollectionName VARCHAR(50) NOT NULL UNIQUE,
    LaunchYear INT NOT NULL,
    CONSTRAINT CHCK_launch_year CHECK (LaunchYear BETWEEN 2000 AND 2100)
);

CREATE TABLE room_types(
    RoomTypeID INT AUTO_INCREMENT PRIMARY KEY,
    RoomName VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE products(
    ProductID INT AUTO_INCREMENT PRIMARY KEY,
    SKU CHAR(8) NOT NULL UNIQUE,
    ProductLabel VARCHAR(100) NOT NULL,
    Description TEXT,
    Price DECIMAL(10,3) NOT NULL,
    CategoryID INT NOT NULL,
    CollectionID INT,
    RoomTypeID INT NOT NULL,
    FOREIGN KEY (CategoryID) REFERENCES categories(CategoryID),
    FOREIGN KEY (CollectionID) REFERENCES collections(CollectionID),
    FOREIGN KEY (RoomTypeID) REFERENCES room_types(RoomTypeID),
    CONSTRAINT CHCK_sku CHECK (CHAR_LENGTH(SKU)=8),
    CONSTRAINT CHCK_price CHECK (Price > 0 AND Price <= 100000)
);

CREATE TABLE product_specifications(
    SpecID INT AUTO_INCREMENT PRIMARY KEY,
    Material VARCHAR(50) NOT NULL,
    Color VARCHAR(30) NOT NULL,
    WidthCm INT NOT NULL,
    DepthCm INT NOT NULL,
    HeightCm INT NOT NULL,
    WeightKg FLOAT,
    ProductID INT NOT NULL UNIQUE,
    FOREIGN KEY (ProductID) REFERENCES products(ProductID) ON DELETE CASCADE,
    CONSTRAINT CHCK_dimensions CHECK (WidthCm > 0 AND DepthCm > 0 AND HeightCm > 0)
);

CREATE TABLE product_images(
    ImageID INT AUTO_INCREMENT PRIMARY KEY,
    FileName VARCHAR(150) NOT NULL,
    AltText VARCHAR(150),
    ProductID INT NOT NULL,
    FOREIGN KEY (ProductID) REFERENCES products(ProductID) ON DELETE CASCADE
);

CREATE TABLE inventory(
    ProductID INT NOT NULL,
    ShowroomID INT NOT NULL,
    Quantity INT NOT NULL DEFAULT 0,
    MinQuantity INT NOT NULL DEFAULT 3,
    LastUpdate DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (ProductID, ShowroomID),
    FOREIGN KEY (ProductID) REFERENCES products(ProductID) ON DELETE CASCADE,
    FOREIGN KEY (ShowroomID) REFERENCES showrooms(ShowroomID),
    CONSTRAINT CHCK_quantity CHECK (Quantity BETWEEN 0 AND 10000),
    CONSTRAINT CHCK_min_quantity CHECK (MinQuantity >= 0)
);

CREATE TABLE inquiries(
    InquiryID INT AUTO_INCREMENT PRIMARY KEY,
    InquiryType VARCHAR(20) NOT NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'New',
    Message VARCHAR(500) NOT NULL,
    VisitDate DATE,
    CreatedAt DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CustomerID INT NOT NULL,
    ShowroomID INT NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES customers(CustomerID),
    FOREIGN KEY (ShowroomID) REFERENCES showrooms(ShowroomID),
    CONSTRAINT CHCK_type CHECK (InquiryType IN ('Inquiry','Quote','Visit')),
    CONSTRAINT CHCK_status CHECK (Status IN ('New','In Progress','Closed','Cancelled')),
    CONSTRAINT CHCK_visit CHECK (InquiryType <> 'Visit' OR VisitDate IS NOT NULL)
);

CREATE TABLE inquiry_items(
    InquiryID INT NOT NULL,
    ProductID INT NOT NULL,
    Quantity INT NOT NULL DEFAULT 1,
    QuotedPrice DECIMAL(10,3),
    PRIMARY KEY (InquiryID, ProductID),
    FOREIGN KEY (InquiryID) REFERENCES inquiries(InquiryID) ON DELETE CASCADE,
    FOREIGN KEY (ProductID) REFERENCES products(ProductID),
    CONSTRAINT CHCK_item_quantity CHECK (Quantity > 0),
    CONSTRAINT CHCK_quoted_price CHECK (QuotedPrice > 0)
);

CREATE TABLE logs(
    LogID INT AUTO_INCREMENT PRIMARY KEY,
    TableName VARCHAR(50) NOT NULL,
    ActionType VARCHAR(10) NOT NULL,
    RecordID INT NOT NULL,
    Details VARCHAR(255),
    LoggedAt DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UserID INT,
    FOREIGN KEY (UserID) REFERENCES users(UserID) ON DELETE SET NULL,
    CONSTRAINT CHCK_action CHECK (ActionType IN ('INSERT','UPDATE','DELETE'))
);

SHOW TABLES;

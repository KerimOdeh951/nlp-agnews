# Online Bookstore Database Management System
## E-Commerce Platform Scenario

---

## 📚 Business Overview

**BookHaven** is an online bookstore that sells physical and digital books, manages inventory, processes customer orders, and handles shipping logistics. The platform needs a robust database system to manage:

- Customer accounts and profiles
- Book catalog with multiple categories
- Shopping cart functionality
- Order processing and payment
- Inventory management
- Shipping and delivery tracking
- Reviews and ratings
- Author and publisher information

---

## 🎯 Business Requirements

### 1. Customer Management
- Customers can register with email and password
- Store customer personal information (name, address, phone)
- Track customer order history
- Manage multiple shipping addresses per customer

### 2. Product Catalog
- Maintain comprehensive book information (title, ISBN, price, description)
- Support multiple authors per book
- Categorize books (Fiction, Non-Fiction, Science, Technology, etc.)
- Track book formats (Hardcover, Paperback, E-book, Audiobook)
- Manage publisher information

### 3. Inventory Management
- Track stock levels for each book
- Alert when inventory is low
- Record supplier information
- Track inventory movements (purchases, sales, returns)

### 4. Order Processing
- Create orders with multiple items
- Calculate totals including taxes and shipping
- Track order status (Pending, Processing, Shipped, Delivered, Cancelled)
- Support multiple payment methods
- Generate invoices

### 5. Shipping & Delivery
- Manage shipping addresses
- Track shipment status
- Record carrier information
- Estimate delivery dates

### 6. Reviews & Ratings
- Customers can review books they've purchased
- Rate books on a 1-5 scale
- Display average ratings

---

## 📊 Database Schema

### Entity Relationship Overview

**Main Entities:**
1. Customers
2. Books
3. Authors
4. Publishers
5. Categories
6. Orders
7. Order_Items
8. Shopping_Cart
9. Reviews
10. Inventory
11. Suppliers
12. Shipping_Addresses
13. Payments
14. Shipments

---

## 🗂️ Detailed Table Structures

### 1. CUSTOMERS Table
```
- customer_id (PK, INT, AUTO_INCREMENT)
- email (VARCHAR(100), UNIQUE, NOT NULL)
- password_hash (VARCHAR(255), NOT NULL)
- first_name (VARCHAR(50), NOT NULL)
- last_name (VARCHAR(50), NOT NULL)
- phone (VARCHAR(20))
- registration_date (DATETIME, DEFAULT CURRENT_TIMESTAMP)
- last_login (DATETIME)
- is_active (BOOLEAN, DEFAULT TRUE)
- loyalty_points (INT, DEFAULT 0)
```

### 2. BOOKS Table
```
- book_id (PK, INT, AUTO_INCREMENT)
- isbn (VARCHAR(13), UNIQUE, NOT NULL)
- title (VARCHAR(200), NOT NULL)
- description (TEXT)
- publisher_id (FK, INT)
- publication_date (DATE)
- language (VARCHAR(50), DEFAULT 'English')
- pages (INT)
- format (ENUM: 'Hardcover', 'Paperback', 'E-book', 'Audiobook')
- price (DECIMAL(10,2), NOT NULL)
- cost (DECIMAL(10,2))
- weight (DECIMAL(5,2)) -- in kg
- dimensions (VARCHAR(50)) -- LxWxH in cm
- cover_image_url (VARCHAR(255))
- is_active (BOOLEAN, DEFAULT TRUE)
- created_at (DATETIME, DEFAULT CURRENT_TIMESTAMP)
```

### 3. AUTHORS Table
```
- author_id (PK, INT, AUTO_INCREMENT)
- first_name (VARCHAR(50), NOT NULL)
- last_name (VARCHAR(50), NOT NULL)
- biography (TEXT)
- birth_date (DATE)
- nationality (VARCHAR(50))
- website (VARCHAR(100))
- photo_url (VARCHAR(255))
```

### 4. BOOK_AUTHORS Table (Many-to-Many)
```
- book_id (FK, INT)
- author_id (FK, INT)
- author_order (INT) -- for multiple authors
- PRIMARY KEY (book_id, author_id)
```

### 5. PUBLISHERS Table
```
- publisher_id (PK, INT, AUTO_INCREMENT)
- name (VARCHAR(100), NOT NULL)
- country (VARCHAR(50))
- website (VARCHAR(100))
- email (VARCHAR(100))
- phone (VARCHAR(20))
```

### 6. CATEGORIES Table
```
- category_id (PK, INT, AUTO_INCREMENT)
- name (VARCHAR(50), NOT NULL, UNIQUE)
- description (TEXT)
- parent_category_id (FK, INT, NULL) -- for subcategories
```

### 7. BOOK_CATEGORIES Table (Many-to-Many)
```
- book_id (FK, INT)
- category_id (FK, INT)
- PRIMARY KEY (book_id, category_id)
```

### 8. INVENTORY Table
```
- inventory_id (PK, INT, AUTO_INCREMENT)
- book_id (FK, INT, UNIQUE)
- quantity_in_stock (INT, NOT NULL, DEFAULT 0)
- reorder_level (INT, DEFAULT 10)
- reorder_quantity (INT, DEFAULT 50)
- warehouse_location (VARCHAR(50))
- last_restocked (DATETIME)
```

### 9. SUPPLIERS Table
```
- supplier_id (PK, INT, AUTO_INCREMENT)
- name (VARCHAR(100), NOT NULL)
- contact_person (VARCHAR(100))
- email (VARCHAR(100))
- phone (VARCHAR(20))
- address (TEXT)
- country (VARCHAR(50))
- payment_terms (VARCHAR(100))
```

### 10. SHIPPING_ADDRESSES Table
```
- address_id (PK, INT, AUTO_INCREMENT)
- customer_id (FK, INT)
- address_label (VARCHAR(50)) -- 'Home', 'Work', etc.
- recipient_name (VARCHAR(100), NOT NULL)
- street_address (VARCHAR(200), NOT NULL)
- city (VARCHAR(50), NOT NULL)
- state_province (VARCHAR(50))
- postal_code (VARCHAR(20), NOT NULL)
- country (VARCHAR(50), NOT NULL)
- phone (VARCHAR(20))
- is_default (BOOLEAN, DEFAULT FALSE)
```

### 11. ORDERS Table
```
- order_id (PK, INT, AUTO_INCREMENT)
- customer_id (FK, INT)
- order_date (DATETIME, DEFAULT CURRENT_TIMESTAMP)
- status (ENUM: 'Pending', 'Processing', 'Shipped', 'Delivered', 'Cancelled', 'Refunded')
- subtotal (DECIMAL(10,2), NOT NULL)
- tax_amount (DECIMAL(10,2), DEFAULT 0)
- shipping_cost (DECIMAL(10,2), DEFAULT 0)
- discount_amount (DECIMAL(10,2), DEFAULT 0)
- total_amount (DECIMAL(10,2), NOT NULL)
- shipping_address_id (FK, INT)
- billing_address_id (FK, INT)
- notes (TEXT)
```

### 12. ORDER_ITEMS Table
```
- order_item_id (PK, INT, AUTO_INCREMENT)
- order_id (FK, INT)
- book_id (FK, INT)
- quantity (INT, NOT NULL)
- unit_price (DECIMAL(10,2), NOT NULL)
- discount (DECIMAL(10,2), DEFAULT 0)
- subtotal (DECIMAL(10,2), NOT NULL)
```

### 13. PAYMENTS Table
```
- payment_id (PK, INT, AUTO_INCREMENT)
- order_id (FK, INT)
- payment_date (DATETIME, DEFAULT CURRENT_TIMESTAMP)
- payment_method (ENUM: 'Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer', 'Cash on Delivery')
- amount (DECIMAL(10,2), NOT NULL)
- transaction_id (VARCHAR(100), UNIQUE)
- status (ENUM: 'Pending', 'Completed', 'Failed', 'Refunded')
- card_last_four (VARCHAR(4)) -- for credit/debit cards
```

### 14. SHIPMENTS Table
```
- shipment_id (PK, INT, AUTO_INCREMENT)
- order_id (FK, INT)
- carrier (VARCHAR(50)) -- 'FedEx', 'UPS', 'DHL', etc.
- tracking_number (VARCHAR(100), UNIQUE)
- ship_date (DATETIME)
- estimated_delivery (DATE)
- actual_delivery (DATETIME)
- status (ENUM: 'Preparing', 'Shipped', 'In Transit', 'Out for Delivery', 'Delivered', 'Failed')
```

### 15. SHOPPING_CART Table
```
- cart_id (PK, INT, AUTO_INCREMENT)
- customer_id (FK, INT)
- book_id (FK, INT)
- quantity (INT, NOT NULL, DEFAULT 1)
- added_date (DATETIME, DEFAULT CURRENT_TIMESTAMP)
- UNIQUE KEY (customer_id, book_id)
```

### 16. REVIEWS Table
```
- review_id (PK, INT, AUTO_INCREMENT)
- book_id (FK, INT)
- customer_id (FK, INT)
- rating (INT, CHECK: 1-5)
- title (VARCHAR(100))
- comment (TEXT)
- review_date (DATETIME, DEFAULT CURRENT_TIMESTAMP)
- is_verified_purchase (BOOLEAN, DEFAULT FALSE)
- helpful_count (INT, DEFAULT 0)
```

---

## 🔗 Relationships

1. **Customers → Orders**: One-to-Many (One customer can have many orders)
2. **Customers → Reviews**: One-to-Many (One customer can write many reviews)
3. **Customers → Shopping_Cart**: One-to-Many (One customer can have many cart items)
4. **Customers → Shipping_Addresses**: One-to-Many (One customer can have multiple addresses)
5. **Books → Authors**: Many-to-Many (via BOOK_AUTHORS)
6. **Books → Categories**: Many-to-Many (via BOOK_CATEGORIES)
7. **Books → Publisher**: Many-to-One (Many books belong to one publisher)
8. **Books → Inventory**: One-to-One (Each book has one inventory record)
9. **Books → Reviews**: One-to-Many (One book can have many reviews)
10. **Orders → Order_Items**: One-to-Many (One order contains many items)
11. **Orders → Payments**: One-to-Many (One order can have multiple payment attempts)
12. **Orders → Shipments**: One-to-One (Each order has one shipment)
13. **Categories → Categories**: Self-referencing (Parent-child for subcategories)

---

## 📝 Sample Business Scenarios

### Scenario 1: Customer Registration and First Purchase
1. New customer "John Doe" registers on the platform
2. Browses books in "Science Fiction" category
3. Adds "Dune" by Frank Herbert to cart
4. Proceeds to checkout
5. Enters shipping address
6. Makes payment via credit card
7. Order is created and inventory is updated
8. Shipment is prepared and tracking number generated

### Scenario 2: Inventory Management
1. System checks inventory levels daily
2. "The Great Gatsby" stock falls below reorder level (10 units)
3. Automatic reorder notification sent to supplier
4. Supplier delivers 50 new copies
5. Inventory updated with new stock
6. Warehouse location recorded

### Scenario 3: Order Fulfillment
1. Customer places order for 3 books
2. Payment is processed and confirmed
3. Order status changes to "Processing"
4. Warehouse picks items from inventory
5. Items are packed and shipped
6. Tracking number sent to customer via email
7. Shipment status updated as it moves
8. Customer receives books and order marked "Delivered"

### Scenario 4: Review and Rating
1. Customer receives book
2. After reading, customer logs in
3. Writes review with 5-star rating
4. Review is marked as "verified purchase"
5. Average rating for book is recalculated
6. Review appears on book's product page

---

## 🔍 Common Database Queries

### Query 1: Get all books by a specific author
```sql
SELECT b.* FROM Books b
JOIN Book_Authors ba ON b.book_id = ba.book_id
JOIN Authors a ON ba.author_id = a.author_id
WHERE a.last_name = 'Herbert' AND a.first_name = 'Frank';
```

### Query 2: Find low stock items
```sql
SELECT b.title, i.quantity_in_stock, i.reorder_level
FROM Books b
JOIN Inventory i ON b.book_id = i.book_id
WHERE i.quantity_in_stock < i.reorder_level;
```

### Query 3: Get customer order history
```sql
SELECT o.order_id, o.order_date, o.total_amount, o.status
FROM Orders o
WHERE o.customer_id = 123
ORDER BY o.order_date DESC;
```

### Query 4: Calculate total sales by category
```sql
SELECT c.name, SUM(oi.subtotal) as total_sales
FROM Categories c
JOIN Book_Categories bc ON c.category_id = bc.category_id
JOIN Books b ON bc.book_id = b.book_id
JOIN Order_Items oi ON b.book_id = oi.book_id
JOIN Orders o ON oi.order_id = o.order_id
WHERE o.status = 'Delivered'
GROUP BY c.category_id
ORDER BY total_sales DESC;
```

### Query 5: Get top-rated books
```sql
SELECT b.title, AVG(r.rating) as avg_rating, COUNT(r.review_id) as review_count
FROM Books b
JOIN Reviews r ON b.book_id = r.book_id
GROUP BY b.book_id
HAVING COUNT(r.review_id) >= 5
ORDER BY avg_rating DESC
LIMIT 10;
```

---

## 🎓 Learning Objectives

This scenario helps you practice:

1. **Database Design**: Creating normalized tables with proper relationships
2. **Primary & Foreign Keys**: Understanding entity relationships
3. **Data Types**: Choosing appropriate data types for different fields
4. **Constraints**: Implementing UNIQUE, NOT NULL, CHECK constraints
5. **Indexes**: Optimizing query performance
6. **Joins**: Writing complex queries with multiple table joins
7. **Aggregations**: Using GROUP BY, COUNT, SUM, AVG functions
8. **Transactions**: Ensuring data consistency in multi-step operations
9. **Triggers**: Automating inventory updates and calculations
10. **Views**: Creating reusable query structures

---

## 🚀 Implementation Steps

1. **Design Phase**: Create ER diagram and normalize tables
2. **Creation Phase**: Write DDL statements to create tables
3. **Population Phase**: Insert sample data
4. **Query Phase**: Write SELECT queries for business requirements
5. **Optimization Phase**: Add indexes and optimize queries
6. **Advanced Phase**: Create views, stored procedures, and triggers

---

## 📦 Next Steps

I can help you create:
- SQL scripts to create all tables
- Sample data insertion scripts
- Common query examples
- Stored procedures for business logic
- Triggers for automation
- Views for reporting
- ER diagram documentation

Let me know which part you'd like to implement first!

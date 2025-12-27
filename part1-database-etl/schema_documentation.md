1. #### **Entity-Relationship Description**



###### **ENTITY:** customers



**Purpose:** Stores master information about customers who place orders on the FlexiMart platform.



**Attributes:**

* customer\_id (INT, PK): System-generated unique identifier for each customer
* first\_name (VARCHAR): Customer’s first name
* last\_name (VARCHAR): Customer’s last name
* email (VARCHAR, UNIQUE): Customer’s email address used as a unique contact identifier
* phone (VARCHAR): Customer’s phone number
* city (VARCHAR): City where the customer resides
* registration\_date (DATE): Date when the customer registered on the platform



**Relationships:**

* One customer can place many orders (1 : M relationship with orders table)





###### **ENTITY:** products



**Purpose:** Stores master data for all products available for sale.



**Attributes:**

* product\_id (INT, PK): System-generated unique product identifier
* product\_name (VARCHAR): Name of the product
* category (VARCHAR): Product category (Electronics, Fashion, Groceries, etc.)
* price (DECIMAL): Selling price of the product
* stock\_quantity (INT): Available inventory count



**Relationships:**

* One product can appear in many order items (1 : M relationship with order\_items table)



###### 

###### **ENTITY:** orders



**Purpose:** Stores order-level transactional information.



**Attributes:**

* order\_id (INT, PK): Unique identifier for each order
* customer\_id (INT, FK): References the customer who placed the order
* order\_date (DATE): Date on which the order was placed
* total\_amount (DECIMAL): Total monetary value of the order
* status (VARCHAR): Order status (Completed, Pending, Cancelled)



**Relationships:**

* Each order belongs to one customer
* One order can contain many order items





###### **ENTITY:** order\_items



**Purpose:** Stores item-level details for each order.



**Attributes:**

* order\_item\_id (INT, PK): Unique identifier for each order line item
* order\_id (INT, FK): References the associated order
* product\_id (INT, FK): References the purchased product
* quantity (INT): Number of units purchased
* unit\_price (DECIMAL): Price per unit at time of purchase
* subtotal (DECIMAL): Calculated as quantity × unit\_price



**Relationships:**

* Many order items belong to one order
* Each order item references one product







#### **2. Normalization Explanation**



The database schema is designed in Third Normal Form (3NF) to ensure data integrity, eliminate redundancy, and prevent data anomalies.



Each table satisfies First Normal Form (1NF) as all attributes contain atomic values with no repeating groups. Second Normal Form (2NF) is achieved because all non-key attributes are fully functionally dependent on their respective primary keys, and no partial dependencies exist.



In the customers table, all attributes depend solely on customer\_id. There are no transitive dependencies, as customer contact and location details are stored only once.

In the products table, product attributes such as price and stock depend entirely on product\_id.

In the orders table, attributes like order date, total amount, and status depend only on order\_id.

In the order\_items table, quantity, unit price, and subtotal depend entirely on order\_item\_id.





**Functional Dependencies:**



* customer\_id -> first\_name, last\_name, email, phone, city, registration\_date
* product\_id -> product\_name, category, price, stock\_quantity
* order\_id -> customer\_id, order\_date, total\_amount, status
* order\_item\_id -> order\_id, product\_id, quantity, unit\_price, subtotal



**This design avoids:**



* Update anomalies: Customer or product details are updated in only one place
* Insert anomalies: Orders can be created without duplicating customer/product data
* Delete anomalies: Removing an order does not remove customer or product records



Thus, the schema is fully normalized to **3NF**.







#### **3. Sample Data Representation**



**customers-**



| customer\_id | first\_name | last\_name | email                                                   | phone          | city    | registration\_date |

| ----------- | ---------- | --------- | ------------------------------------------------------- | -------------- | ------- | ----------------- |

| 1           | Rahul      | Sharma    | \[rahul.sharma@gmail.com](mailto:rahul.sharma@gmail.com) | +91-9876543210 | Delhi   | 2023-01-15        |

| 2           | Anjali     | Verma     | \[anjali.verma@gmail.com](mailto:anjali.verma@gmail.com) | +91-9123456789 | Mumbai  | 2023-02-10        |





**products-**



| product\_id | product\_name       | category    | price | stock\_quantity |

| ---------- | ------------------ | ----------- | ----- | -------------- |

| 1          | Samsung Galaxy S21 | Electronics | 45999 | 150            |

| 2          | Nike Running Shoes | Fashion     | 3499  | 80             |





**orders-**



| order\_id | customer\_id | order\_date | total\_amount | status    |

| -------- | ----------- | ---------- | ------------ | --------- |

| 1        | 1           | 2024-01-15 | 45999        | Completed |

| 2        | 2           | 2024-01-16 | 5998         | Completed |





**order\_items-**



| order\_item\_id | order\_id | product\_id | quantity | unit\_price | subtotal |

| ------------- | -------- | ---------- | -------- | ---------- | -------- |

| 1             | 1        | 1          | 1        | 45999      | 45999    |

| 2             | 2        | 2          | 2        | 2999       | 5998     |










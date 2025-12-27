### **Section 1: Schema Overview**



###### **FACT TABLE: fact\_sales**



###### Grain:

One row per product per order line item.



###### Business Process:

Captures individual sales transactions at the most granular level.



###### Measures (Numeric Facts):

quantity\_sold – Number of units sold

unit\_price – Price per unit at the time of transaction

discount\_amount – Discount applied on the line item

total\_amount – Final amount calculated as (quantity\_sold × unit\_price) − discount\_amount



###### Foreign Keys:

date\_key → dim\_date

product\_key → dim\_product

customer\_key → dim\_customer







###### **DIMENSION TABLE: dim\_date**



###### Purpose:

Supports time-based analysis such as daily, monthly, quarterly, and yearly trends.



###### Type:

Conformed dimension

###### 

###### Attributes:

date\_key (PK): Surrogate key (integer in YYYYMMDD format)

full\_date: Actual calendar date

day\_of\_week: Monday, Tuesday, etc.

month: Numeric month (1–12)

month\_name: January, February, etc.

quarter: Q1, Q2, Q3, Q4

year: Calendar year (e.g., 2023, 2024)

is\_weekend: Boolean flag (true/false)









###### **DIMENSION TABLE: dim\_product**



###### Purpose:

Provides descriptive attributes for product-level analysis.



###### Type:

Conformed dimension

###### 

###### Attributes:

product\_key (PK): Surrogate key

product\_id: Business/natural product identifier

product\_name: Name of the product

category: Product category (e.g., Electronics, Apparel)

brand: Product brand

price\_band: Price segmentation (Low / Medium / High)

is\_active: Indicates if the product is currently sold









###### **DIMENSION TABLE: dim\_customer**

###### 

###### Purpose:

Enables customer segmentation and demographic analysis.



###### Type:

Conformed dimension

###### 

###### Attributes:

customer\_key (PK): Surrogate key

customer\_id: Business/natural customer identifier

customer\_name: Full name of customer

city: Customer city

state: Customer state

country: Customer country

customer\_segment: Retail / Wholesale / Corporate

registration\_date: Date when the customer registered



###### 





### **Section 2: Design Decisions**



The star schema is designed at the transaction line-item level to preserve maximum detail. This granularity enables accurate aggregation across products, customers, and time while still allowing flexible reporting at higher levels such as monthly revenue or category-level sales.



Surrogate keys are used instead of natural business keys to improve query performance, ensure consistency across systems, and handle slowly changing dimensions. Business keys like product\_id or customer\_id may change or be reused, whereas surrogate keys remain stable and optimized for joins.



This design supports drill-down and roll-up operations effectively. Analysts can roll up sales from daily to monthly or yearly levels using dim\_date, or drill down from total revenue to 

individual products or customers using dim\_product and dim\_customer. The separation of facts and dimensions ensures scalability and ease of maintenance as data volume grows.











### **Section 3: Sample Data Flow**



**Source Transaction-**



Order #101

Customer: John Doe

Product: Laptop

Quantity: 2

Unit Price: 50,000

Order Date: 15-Jan-2024





**Becomes in Data Warehouse:**



fact\_sales: {

&nbsp; date\_key: 20240115,

&nbsp; product\_key: 5,

&nbsp; customer\_key: 12,

&nbsp; quantity\_sold: 2,

&nbsp; unit\_price: 50000,

&nbsp; total\_amount: 100000

}





dim\_date: {

&nbsp; "product\_key": 5,

&nbsp; "product\_name": "Laptop",

&nbsp; "category": "Electronics",

&nbsp; "brand": "ABC",

&nbsp; "price\_band": "High"

}





dim\_product: {

&nbsp; "product\_key": 5,

&nbsp; "product\_name": "Laptop",

&nbsp; "category": "Electronics",

&nbsp; "brand": "ABC",

&nbsp; "price\_band": "High"

}





dim\_customer: {

&nbsp; "customer\_key": 12,

&nbsp; "customer\_name": "John Doe",

&nbsp; "city": "Mumbai",

&nbsp; "customer\_segment": "Retail"

}


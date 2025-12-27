# **# FlexiMart Data Architecture Project**



**Student Name:** Mudit Raj Kaith  
**Student ID:** 25071759  
**Email:** muditraj.kaith@gmail.com
**Date:** 28/12/2025





## **## Project Overview**

This project implements an end-to-end data architecture for FlexiMart, covering transactional database design, ETL pipelines, NoSQL modeling, and data warehousing. The solution enables operational reporting, flexible product catalog management using MongoDB, and analytical insights through a star-schema-based data warehouse.





## **## Repository Structure**



├── part1-database-etl/

│   ├── etl\_pipeline.py

│   ├── schema\_documentation.md

│   ├── business\_queries.sql

│   └── data\_quality\_report.txt

├── part2-nosql/

│   ├── nosql\_analysis.md

│   ├── mongodb\_operations.js

│   └── products\_catalog.json

├── part3-datawarehouse/

│   ├── star\_schema\_design.md

│   ├── warehouse\_schema.sql

│   ├── warehouse\_data.sql

│   └── analytics\_queries.sql

└── README.md





## **## Technologies Used**



\- Python 3.x (pandas, mysql-connector-python)

\- MySQL 8.x

\- MongoDB 6.x

\- SQL, MongoDB Aggregation Framework

\- Markdown for documentation





## **## Setup Instructions**



###### **### Database Setup (MySQL)**



\# Create transactional and warehouse databases

mysql -u root -p -e "CREATE DATABASE fleximart;"

mysql -u root -p -e "CREATE DATABASE fleximart\_dw;"





\# Run Part 1 - ETL Pipeline

python part1-database-etl/etl\_pipeline.py



\# Run Part 1 - Business Queries

mysql -u root -p fleximart < part1-database-etl/business\_queries.sql



\# Run Part 3 - Data Warehouse

mysql -u root -p fleximart\_dw < part3-datawarehouse/warehouse\_schema.sql

mysql -u root -p fleximart\_dw < part3-datawarehouse/warehouse\_data.sql

mysql -u root -p fleximart\_dw < part3-datawarehouse/analytics\_queries.sql





###### **### MongoDB Setup**



mongosh < part2-nosql/mongodb\_operations.js





###### **### Key Learnings**



This project strengthened my understanding of relational database normalization, ETL pipeline design, and referential integrity. I learned how NoSQL databases like MongoDB support flexible schemas and nested data, and how star schemas enable efficient analytical querying using OLAP techniques. The project also reinforced the importance of documentation and data quality checks in real-world data systems.





###### **### Challenges Faced**



1. Foreign key constraint errors in fact tables

-> Solved by aligning fact table keys strictly with dimension tables and validating date ranges.



2\. MongoDB tooling and environment setup

-> Resolved by understanding the difference between mongosh, mongoimport, and MongoDB Compass usage.



3\. Data segmentation results not matching expectations

-> Learned to interpret results based on actual data distribution rather than assuming all segments must exist.








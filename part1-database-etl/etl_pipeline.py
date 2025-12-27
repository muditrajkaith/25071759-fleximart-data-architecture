
%reset -f
import pandas as pd
import numpy as np


# Reading the raw csv files
customers_raw = pd.read_csv("customers_raw.csv")
products_raw = pd.read_csv("products_raw.csv")
sales_raw = pd.read_csv("sales_raw.csv")


# ============================
# DATA QUALITY METRICS- will be used at the end to create report
# ============================

dq_metrics = {}


# =============================================================================
# Customers data transformation--
# =============================================================================

# Recording initial dataframe setup before transformations
dq_metrics["customers_initial"] = len(customers_raw)
dq_metrics["customers_missing_email_filled"] = customers_raw["email"].isna().sum()


# Removing duplicates
customers_raw = customers_raw.drop_duplicates()


# Filling up the blanks in the column "email" in the customers_raw table using the two columns
# first_name and last_name as "first_name.last_name@gmail.com"
customers_raw['email'] = customers_raw['email'].replace('', np.nan)
customers_raw['email'] = customers_raw['email'].fillna(
    customers_raw['first_name'].str.lower() + '.' +
    customers_raw['last_name'].str.lower() + '@gmail.com')


# Creating a function to standardize phone number values
import re

def standardize_phone(phone):
    if pd.isna(phone):
        return None
    
    # Convert to string (handles scientific notation)
    phone = str(phone)
    
    # Remove non-digit characters
    digits = re.sub(r'\D', '', phone)
    
    # Keep last 10 digits (Indian mobile number)
    if len(digits) >= 10:
        digits = digits[-10:]
    
    return f"+91-{digits}"


# Applying the above function to the 'phone' column of the customers_raw dataframe
customers_raw['phone'] = customers_raw['phone'].apply(standardize_phone)
   
# Standardizing date formats
customers_raw['registration_date'] = pd.to_datetime(
    customers_raw['registration_date'],
    format='mixed',
    errors='coerce',
    infer_datetime_format=True).dt.strftime('%Y-%m-%d')



# Getting a count of duplicate entries which were dropped
dq_metrics["customers_duplicates_removed"] = dq_metrics["customers_initial"] - len(customers_raw)




# =============================================================================
# Products data transformation--
# =============================================================================

# Recording initial dataframe setup before transformations
dq_metrics["products_initial"] = len(products_raw)
dq_metrics["products_missing_price_filled"] = products_raw["price"].isna().sum()
dq_metrics["products_missing_stock_filled"] = products_raw["stock_quantity"].isna().sum()


# Standardizing category names-
products_raw['category'] = products_raw['category'].str.strip().str.title()


# Removing duplicates
products_raw = products_raw.drop_duplicates()


# Replacing blanks in the price column with median price value
median_price = products_raw.loc[products_raw["category"] == "Electronics","price"].median()
products_raw["price"].fillna(median_price, inplace=True)


# Replacing blanks in the stock column with default 0 value
products_raw["stock_quantity"].fillna(0, inplace=True)


# Getting a count of duplicate entries which were dropped
dq_metrics["products_duplicates_removed"] = dq_metrics['products_initial'] - len(products_raw)



# =============================================================================
# Sales data transformation--
# =============================================================================

# Recording initial dataframe setup before transformations
dq_metrics["sales_initial"] = len(sales_raw)


# Removing duplicates
sales_raw = sales_raw.drop_duplicates()
dq_metrics["sales_duplicates_removed"] = dq_metrics["sales_initial"] - len(sales_raw)
sales_before_drop = len(sales_raw)



# Standardizing date formats
sales_raw['transaction_date'] = pd.to_datetime(
    sales_raw['transaction_date'],
    format='mixed',
    errors='coerce',
    infer_datetime_format=True).dt.strftime('%Y-%m-%d')


# Dropping rows with blanks in the columns "customer_id" and "product_id"
sales_raw["customer_id"] = sales_raw["customer_id"].replace(r'^\s*$', pd.NA, regex=True)
sales_raw["product_id"] = sales_raw["product_id"].replace(r'^\s*$', pd.NA, regex=True)

sales_raw = sales_raw.dropna(subset=["customer_id", "product_id"]).reset_index(drop=True)


# Getting a count of duplicate entries which were dropped
dq_metrics["sales_rows_dropped_missing_keys"] = sales_before_drop - len(sales_raw)



# =============================================================================
# Establishing connection
# =============================================================================

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySql@For_Masai",   # use your password
    database="fleximart"
)

cursor = conn.cursor()



# cursor.execute("DELETE FROM order_items;")
# cursor.execute("DELETE FROM orders;")
# cursor.execute("DELETE FROM customers;")
# cursor.execute("DELETE FROM products;")
# conn.commit()



# =============================================================================
# Loading customers table
# =============================================================================

insert_query = """
INSERT INTO customers (
    first_name,
    last_name,
    email,
    phone,
    city,
    registration_date
)
VALUES (%s, %s, %s, %s, %s, %s)
"""

customer_records = customers_raw[
    ["first_name", "last_name", "email", "phone", "city", "registration_date"]
].values.tolist()

for record in customer_records:
    try:
        cursor.execute(insert_query, record)
    except mysql.connector.Error as err:
        print("Customer insert error:", err)

conn.commit()

cursor.execute("SELECT COUNT(*) FROM customers;")
print("Customers loaded:", cursor.fetchone()[0])


# Creating mapping table
customers_db = pd.read_sql(
    "SELECT customer_id, email FROM customers",
    conn
)

customers_raw["email_key"] = customers_raw["email"]

customer_lookup = customers_raw.merge(
    customers_db,
    left_on="email_key",
    right_on="email",
    how="left"
)[["customer_id_x", "customer_id_y"]]

customer_lookup.columns = ["customer_code", "customer_id"]



# =============================================================================
# Loading products table
# =============================================================================

insert_query = """
INSERT INTO products (
    product_name,
    category,
    price,
    stock_quantity
)
VALUES (%s, %s, %s, %s)
"""

product_records = products_raw[
    ["product_name", "category", "price", "stock_quantity"]
].values.tolist()

success_count = 0
error_count = 0

for record in product_records:
    try:
        cursor.execute(insert_query, tuple(record))
        success_count += 1
    except mysql.connector.Error as err:
        print(f"Error inserting product {record}: {err}")
        error_count += 1

conn.commit()

cursor.execute("SELECT COUNT(*) FROM products;")
print("Total products in DB:", cursor.fetchone()[0])


# Creating mapping table
products_db = pd.read_sql(
    "SELECT product_id, product_name FROM products",
    conn
)

product_lookup = products_raw.merge(
    products_db,
    on="product_name",
    how="left"
)[["product_id_x", "product_id_y"]]

product_lookup.columns = ["product_code", "product_id"]




# =============================================================================
# Creating Orders from Sales
# =============================================================================

sales_mapped = sales_raw.merge(
    customer_lookup,
    left_on="customer_id",
    right_on="customer_code",
    how="left")

orders_df = sales_mapped.groupby(
    ["customer_id_y", "transaction_date", "status"],
    as_index=False).agg(total_amount=("unit_price", lambda x: (x * sales_mapped.loc[x.index, "quantity"]).sum()))

orders_df.columns = ["customer_id", "order_date", "status", "total_amount"]
orders_df = orders_df[["customer_id", "order_date", "total_amount", "status"]]

# Insert into orders
insert_query = """
INSERT INTO orders (
    customer_id,
    order_date,
    total_amount,
    status
)
VALUES (%s, %s, %s, %s)
"""

for row in orders_df.values.tolist():
    cursor.execute(insert_query, row)

conn.commit()





# =============================================================================
# Creating Order_items from Sales
# =============================================================================

# Attach customer_id (INT) to sales
sales_mapped = sales_raw.merge(customer_lookup,left_on="customer_id",right_on="customer_code",how="left")


# Attach product_id (INT) to sales
sales_mapped = sales_mapped.merge(product_lookup,left_on="product_id",right_on="product_code",how="left")


# FETCH ORDER IDS FROM DATABASE
orders_db = pd.read_sql("SELECT order_id, customer_id, order_date FROM orders",conn)


# ATTACH order_id TO SALES
sales_mapped["transaction_date"] = pd.to_datetime(sales_mapped["transaction_date"]).dt.date
orders_db["order_date"] = pd.to_datetime(orders_db["order_date"]).dt.date

sales_mapped = sales_mapped.merge(orders_db,left_on=["customer_id_y", "transaction_date"],
                                  right_on=["customer_id", "order_date"],how="left")


# PREPARE order_items DATAFRAME
order_items_df = sales_mapped[["order_id","product_id_y","quantity","unit_price"]].copy()
order_items_df["subtotal"] = (order_items_df["quantity"] * order_items_df["unit_price"])

order_items_df.columns = ["order_id","product_id","quantity","unit_price","subtotal"]


# LOAD order_items INTO MYSQL
insert_query = """
INSERT INTO order_items (
    order_id,
    product_id,
    quantity,
    unit_price,
    subtotal
)
VALUES (%s, %s, %s, %s, %s)
"""

success_count = 0
error_count = 0

for record in order_items_df.values.tolist():
    try:
        cursor.execute(insert_query, record)
        success_count += 1
    except mysql.connector.Error as err:
        print("Order_item insert error:", err)
        error_count += 1

conn.commit()

print("Order items loaded:", success_count)
print("Errors:", error_count)


# FINAL VALIDATION
cursor.execute("SELECT COUNT(*) FROM order_items;")
print("Total order_items in DB:", cursor.fetchone()[0])



# Getting a count of final rows in each loaded table
cursor.execute("SELECT COUNT(*) FROM customers;")
dq_metrics["customers_loaded"] = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM products;")
dq_metrics["products_loaded"] = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM orders;")
dq_metrics["orders_loaded"] = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM order_items;")
dq_metrics["order_items_loaded"] = cursor.fetchone()[0]



# =============================================================================
# Generating text file with data quality report-
# =============================================================================

report_lines = [
    "DATA QUALITY REPORT - FLEXIMART ETL",
    "=" * 40,
    "",
    "CUSTOMERS",
    f"Records read                : {dq_metrics['customers_initial']}",
    f"Duplicates removed          : {dq_metrics['customers_duplicates_removed']}",
    f"Missing emails handled      : {dq_metrics['customers_missing_email_filled']}",
    f"Records loaded successfully : {dq_metrics['customers_loaded']}",
    "",
    "PRODUCTS",
    f"Records read                : {dq_metrics['products_initial']}",
    f"Duplicates removed          : {dq_metrics['products_duplicates_removed']}",
    f"Missing prices handled      : {dq_metrics['products_missing_price_filled']}",
    f"Missing stock handled       : {dq_metrics['products_missing_stock_filled']}",
    f"Records loaded successfully : {dq_metrics['products_loaded']}",
    "",
    "SALES",
    f"Records read                : {dq_metrics['sales_initial']}",
    f"Duplicates removed          : {dq_metrics['sales_duplicates_removed']}",
    f"Rows dropped (missing keys) : {dq_metrics['sales_rows_dropped_missing_keys']}",
    "",
    "ORDERS & ORDER ITEMS",
    f"Orders created              : {dq_metrics['orders_loaded']}",
    f"Order items created         : {dq_metrics['order_items_loaded']}",
    "",
    "=" * 40,
    "ETL STATUS: COMPLETED SUCCESSFULLY"
]

with open("data_quality_report.txt", "w") as f:
    f.write("\n".join(report_lines))

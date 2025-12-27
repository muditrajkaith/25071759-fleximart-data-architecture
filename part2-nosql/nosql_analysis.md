#### **Section A: Limitations of RDBMS**



Relational databases like MySQL work best when data has a fixed, well-defined structure. However, they struggle in scenarios where product attributes vary significantly across categories. For example, laptops require attributes such as RAM, processor, and storage, while shoes require size, color, and material. In an RDBMS, accommodating such variability would require either creating many nullable columns or splitting attributes into multiple related tables, increasing complexity and reducing query efficiency.



Frequent schema changes are another limitation. Each time a new product type with new attributes is introduced, the database schema must be altered using ALTER TABLE, which is costly, risky in production environments, and affects existing applications. This makes rapid iteration difficult.



Additionally, storing customer reviews as nested data is not natural in relational systems. Reviews would require separate tables and joins, increasing query complexity and impacting performance when retrieving product data along with reviews.







#### **Section B: NoSQL Benefits**



MongoDB addresses these challenges through its flexible, document-based schema. Each product can be stored as a JSON-like document where attributes vary by product type without enforcing a rigid structure. For example, a laptop document can store RAM and processor details, while a shoe document can store size and color, all within the same collection. This flexibility eliminates the need for frequent schema migrations.



MongoDB also supports embedded documents, making it ideal for storing customer reviews directly inside the product document. This allows product details and reviews to be retrieved in a single query, improving read performance and simplifying data access patterns.



Furthermore, MongoDB is designed for horizontal scalability. It can distribute data across multiple servers using sharding, making it well-suited for large-scale product catalogs with high read and write volumes. This scalability is harder to achieve with traditional relational databases.







#### **Section C: Trade-offs**



Despite its advantages, MongoDB has notable trade-offs compared to MySQL. First, it provides weaker transactional guarantees. While MongoDB supports transactions, they are more complex and less mature than those in relational databases, making MySQL a better choice for financial or order-processing systems.



Second, MongoDB lacks strict schema enforcement by default. While flexibility is beneficial, it can also lead to inconsistent data if validation rules are not carefully designed. This increases the responsibility on application logic to maintain data quality, which is naturally enforced in relational databases.


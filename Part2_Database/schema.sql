Companies
---------
id (PK), name, contact_email
Warehouses
-----------
id (PK), company_id (FK -> Companies.id), name, location
Products
---------
id (PK), name, sku (unique), price (decimal)
Inventories
------------
id (PK), product_id (FK), warehouse_id (FK), quantity, last_updated
Inventory_History
------------------
id (PK), inventory_id (FK), change, reason, timestamp
Suppliers
----------
id (PK), name, contact_email
Product_Suppliers
------------------
product_id (FK), supplier_id (FK)
Bundles
--------
bundle_id (FK -> Products.id), component_product_id (FK -> Products.id), quantity

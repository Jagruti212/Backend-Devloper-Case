# Part 2 — Database Design
Schema covers: companies, warehouses, suppliers, products (with unique SKU and per-product threshold), inventory, inventory history, and product bundles.

## Missing Requirements to Clarify
1) Bundle behavior on sale (reduce components automatically?)
2) Can a product have multiple suppliers?
3) Access control / roles needed?
4) Retention for history tables?
5) Backorder/negative inventory allowed?

## How to Try (SQLite)
You can load `schema.sql` into any SQLite DB (e.g., with `sqlite3`):
```
sqlite3 stockflow.db < schema.sql
```

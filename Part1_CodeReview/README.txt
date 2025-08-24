# Part 1 — Code Review & Debugging (Flask)
This sample implements a corrected `/api/products` endpoint with:
- field validation
- SKU uniqueness
- single transaction
- error handling and rollback
- product independent of warehouse (inventory table holds warehouse link)

## Run
```
python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
python app.py
```
POST to http://127.0.0.1:5000/api/products
Body:
{
  "name": "Test",
  "sku": "SKU-1",
  "price": 159.0,
  "warehouse_id": 1,
  "initial_quantity": 50
}

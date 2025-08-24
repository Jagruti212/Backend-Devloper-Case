# Part 3 — Low Stock Alert API
Endpoint:
GET /api/companies/{company_id}/alerts/low-stock?threshold=<optional>

- Uses per-product threshold (`low_stock_threshold`), unless an override is provided via query param.
- Returns product, warehouse and supplier info for items below threshold.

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
Try:
http://127.0.0.1:5000/api/companies/1/alerts/low-stock
or
http://127.0.0.1:5000/api/companies/1/alerts/low-stock?threshold=18

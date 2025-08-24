
from flask import request, jsonify
from sqlalchemy.exc import IntegrityError
from decimal import Decimal
@app.route('/api/products', methods=['POST'])
def create_product():
data = request.json or {}
required_fields = ['name', 'sku', 'price', 'warehouse_id', 'initial_quantity']
for field in required_fields:
if field not in data:
return jsonify({"error": f"Missing field: {field}"}), 400
try:
price = Decimal(str(data['price']))
quantity = int(data['initial_quantity'])
if quantity < 0:
return jsonify({"error": "Quantity cannot be negative"}), 400
except Exception:
return jsonify({"error": "Invalid numeric input"}), 400
try:
product = Product(name=data['name'], sku=data['sku'], price=price)
db.session.add(product)
db.session.flush()
inventory = Inventory(product_id=product.id,
warehouse_id=data['warehouse_id'],
quantity=quantity)
db.session.add(inventory)
db.session.commit()
except IntegrityError:
db.session.rollback()
return jsonify({"error": "SKU must be unique"}), 400
except Exception as e:
db.session.rollback()
return jsonify({"error": str(e)}), 500
return jsonify({"message": "Product created", "product_id": product.id}), 201
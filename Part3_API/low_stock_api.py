from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stockflow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

class Warehouse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    name = db.Column(db.String(100))

class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    contact_email = db.Column(db.String(100))

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    sku = db.Column(db.String(50), unique=True, nullable=False)
    price = db.Column(db.Float, nullable=False)
    supplier_id = db.Column(db.Integer, db.ForeignKey('supplier.id'))

class Inventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'), nullable=False)
    quantity = db.Column(db.Integer, default=0)

@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alert(company_id):
    threshold = request.args.get("threshold", default=10, type=int)
    query = db.session.query(
        Product.id,
        Product.name,
        Inventory.warehouse_id,
        Inventory.quantity,
        Product.price,
        Supplier.name.label("supplier_name"),
        Supplier.contact_email
    ).join(Inventory, Product.id == Inventory.product_id) \
     .join(Supplier, Supplier.id == Product.supplier_id) \
     .join(Warehouse, Warehouse.id == Inventory.warehouse_id) \
     .filter(Warehouse.company_id == company_id) \
     .filter(Inventory.quantity < threshold)

    results = []
    for row in query.all():
        results.append({
            "product_id": row.id,
            "product_name": row.name,
            "warehouse_id": row.warehouse_id,
            "quantity": row.quantity,
            "threshold": threshold,
            "supplier": {
                "name": row.supplier_name,
                "email": row.contact_email
            }
        })
    return {"low_stock_alerts": results}, 200

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

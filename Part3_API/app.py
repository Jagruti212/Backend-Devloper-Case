@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
alerts = []
query = db.session.query(
Product.id.label("product_id"),
Product.name.label("product_name"),
Product.sku,
Warehouse.id.label("warehouse_id"),
Warehouse.name.label("warehouse_name"),
Inventory.quantity.label("current_stock"),
Product.low_stock_threshold.label("threshold"),
Supplier.id.label("supplier_id"),
Supplier.name.label("supplier_name"),
Supplier.contact_email
).join(Inventory, Inventory.product_id==Product.id) .join(Warehouse, Warehouse.id==Inventory.warehouse_id) for row in query.all():
alerts.append({
"product_id": row.product_id,
"product_name": row.product_name,
"sku": row.sku,
"warehouse_id": row.warehouse_id,
"warehouse_name": row.warehouse_name,
"current_stock": row.current_stock,
"threshold": row.threshold,
"days_until_stockout": max(1, row.current_stock // 2),
"supplier": {
"id": row.supplier_id,
"name": row.supplier_name,
"contact_email": row.contact_email
}
})
return jsonify({"alerts": alerts, "total_alerts": len(alerts)})
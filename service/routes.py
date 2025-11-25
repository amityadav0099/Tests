from flask import Flask, jsonify, request
from service.models import ProductStore, Product

app = Flask(__name__)
store = ProductStore()

@app.route("/products/<int:product_id>", methods=["GET"])
def read_product(product_id):
    product = store.find_by_id(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product.__dict__), 200

@app.route("/products", methods=["GET"])
def list_products():
    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")

    if name:
        return jsonify([p.__dict__ for p in store.find_by_name(name)])
    if category:
        return jsonify([p.__dict__ for p in store.find_by_category(category)])
    if available:
        available = available.lower() == "true"
        return jsonify([p.__dict__ for p in store.find_by_availability(available)])

    return jsonify([p.__dict__ for p in store.list_all()])

@app.route("/products", methods=["POST"])
def create_product():
    data = request.json
    product = Product(**data)
    store.add(product)
    return jsonify(product.__dict__), 201

@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    product = store.find_by_id(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    data = request.json
    for k, v in data.items():
        setattr(product, k, v)

    store.update(product)
    return jsonify(product.__dict__), 200

@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    store.delete(product_id)
    return "", 204

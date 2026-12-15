from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Python Programming", "category": "Books", "price": 499},
    {"id": 2, "name": "Wireless Mouse", "category": "Electronics", "price": 799},
    {"id": 3, "name": "Data Science Basics", "category": "Books", "price": 599},
]

@app.get("/")
def home():
    return jsonify({"service": "catalog-service", "message": "Catalog Service is running"})

@app.get("/health")
def health():
    return jsonify({"status": "healthy", "service": "catalog-service"})

@app.get("/products")
def get_products():
    return jsonify(PRODUCTS)

@app.get("/products/<int:product_id>")
def get_product(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))

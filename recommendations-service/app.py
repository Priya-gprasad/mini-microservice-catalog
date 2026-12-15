import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

CATALOG_SERVICE_URL = os.environ.get("CATALOG_SERVICE_URL", "http://127.0.0.1:8000")
USERS_SERVICE_URL = os.environ.get("USERS_SERVICE_URL", "http://127.0.0.1:8001")

@app.get("/")
def home():
    return jsonify({
        "service": "recommendations-service",
        "message": "Recommendations Service is running"
    })

@app.get("/health")
def health():
    return jsonify({"status": "healthy", "service": "recommendations-service"})

@app.get("/recommendations/<int:user_id>")
def recommendations(user_id):
    try:
        user_response = requests.get(f"{USERS_SERVICE_URL}/users/{user_id}", timeout=5)
        catalog_response = requests.get(f"{CATALOG_SERVICE_URL}/products", timeout=5)
        user_response.raise_for_status()
        catalog_response.raise_for_status()

        user = user_response.json()
        products = catalog_response.json()
        interests = user.get("interests", [])
        matches = [p for p in products if p.get("category") in interests]

        return jsonify({
            "user": user,
            "recommendations": matches,
            "message": "Recommendations generated using Users and Catalog services"
        })
    except requests.RequestException as error:
        return jsonify({
            "error": "A dependent service could not be reached",
            "details": str(error)
        }), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8002)))

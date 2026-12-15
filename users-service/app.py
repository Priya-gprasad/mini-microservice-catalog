from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Aarav", "interests": ["Books", "Electronics"]},
    {"id": 2, "name": "Diya", "interests": ["Books"]},
    {"id": 3, "name": "Kabir", "interests": ["Electronics"]},
]

@app.get("/")
def home():
    return jsonify({"service": "users-service", "message": "Users Service is running"})

@app.get("/health")
def health():
    return jsonify({"status": "healthy", "service": "users-service"})

@app.get("/users")
def get_users():
    return jsonify(USERS)

@app.get("/users/<int:user_id>")
def get_user(user_id):
    user = next((u for u in USERS if u["id"] == user_id), None)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8001)))

"""
Mass Assignment — versão segura.

O mesmo payload malicioso é aceito, mas o papel é ignorado:
    curl -X POST http://localhost:5031/users \\
        -H "Content-Type: application/json" \\
        -d '{"name": "Eve", "email": "eve@example.com", "password": "hunter2", "role": "admin"}'
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

users = []


@app.post("/users")
def create_user():
    data = request.get_json()
    user = {
        "id": len(users) + 1,
        "name": data["name"],
        "email": data["email"],
        "role": "user",
    }
    users.append(user)
    return jsonify(user), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5031)

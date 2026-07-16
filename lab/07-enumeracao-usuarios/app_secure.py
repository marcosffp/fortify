"""
Enumeração de usuários — versão segura.

O mesmo par de requisições recebe sempre a mesma resposta genérica:
    curl -X POST http://localhost:5071/login \\
        -H "Content-Type: application/json" \\
        -d '{"email": "ghost@example.com", "password": "qualquer"}'
    # -> 401 "invalid credentials"

    curl -X POST http://localhost:5071/login \\
        -H "Content-Type: application/json" \\
        -d '{"email": "alice@example.com", "password": "senha-errada"}'
    # -> 401 "invalid credentials"
"""
from flask import Flask, jsonify, request

from lab.common.mock_data import check_password

app = Flask(__name__)


@app.post("/login")
def login():
    data = request.get_json()
    email = data.get("email", "")
    password = data.get("password", "")

    if check_password(email, password):
        return jsonify(message="login successful"), 200
    return jsonify(error="invalid credentials"), 401


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5071)

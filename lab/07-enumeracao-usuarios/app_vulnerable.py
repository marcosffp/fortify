"""
Enumeração de usuários — versão vulnerável.

Exemplo de ataque (a diferença de status HTTP revela quais emails existem):
    curl -X POST http://localhost:5070/login \\
        -H "Content-Type: application/json" \\
        -d '{"email": "ghost@example.com", "password": "qualquer"}'
    # -> 404 "user not found"

    curl -X POST http://localhost:5070/login \\
        -H "Content-Type: application/json" \\
        -d '{"email": "alice@example.com", "password": "senha-errada"}'
    # -> 401 "invalid password"
"""
from flask import Flask, jsonify, request

from lab.common.mock_data import CREDENTIALS, check_password

app = Flask(__name__)


@app.post("/login")
def login():
    data = request.get_json()
    email = data.get("email", "")
    password = data.get("password", "")

    if email not in CREDENTIALS:
        return jsonify(error="user not found"), 404
    if not check_password(email, password):
        return jsonify(error="invalid password"), 401
    return jsonify(message="login successful"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5070)

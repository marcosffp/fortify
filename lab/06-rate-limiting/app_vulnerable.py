"""
Rate Limiting / Brute Force — versão vulnerável.

Exemplo de ataque (nenhuma tentativa é bloqueada, mesmo em sequência):
    for i in $(seq 1 20); do
        curl -X POST http://localhost:5060/login \\
            -H "Content-Type: application/json" \\
            -d '{"email": "alice@example.com", "password": "tentativa-'$i'"}'
    done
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
    app.run(host="0.0.0.0", port=5060)

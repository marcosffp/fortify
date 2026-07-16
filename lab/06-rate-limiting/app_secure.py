"""
Rate Limiting / Brute Force — versão segura.

A partir da 6ª tentativa malsucedida para o mesmo email, a conta fica
bloqueada — mesmo que a senha correta seja usada na tentativa seguinte:
    curl -X POST http://localhost:5061/login \\
        -H "Content-Type: application/json" \\
        -d '{"email": "alice@example.com", "password": "password123"}'
"""
from flask import Flask, jsonify, request

from lab.common.mock_data import check_password

app = Flask(__name__)

MAX_ATTEMPTS = 5
failed_attempts_by_email: dict[str, int] = {}


@app.post("/login")
def login():
    data = request.get_json()
    email = data.get("email", "")
    password = data.get("password", "")

    if failed_attempts_by_email.get(email, 0) >= MAX_ATTEMPTS:
        return jsonify(error="too many attempts"), 429

    if check_password(email, password):
        failed_attempts_by_email[email] = 0
        return jsonify(message="login successful"), 200

    failed_attempts_by_email[email] = failed_attempts_by_email.get(email, 0) + 1
    return jsonify(error="invalid credentials"), 401


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5061)

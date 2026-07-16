"""
JWT alg confusion / assinatura fraca — versão vulnerável.

Exemplo de ataque (token forjado com uma chave qualquer, diferente da
configurada na aplicação):
    python -c "import jwt; print(jwt.encode({'user_id': 1}, 'attacker-secret', algorithm='HS256'))"
    curl -H "Authorization: Bearer <token-forjado>" http://localhost:5020/profile
"""
import jwt
from flask import Flask, jsonify, request

from lab.common.mock_data import find_user_by_id

app = Flask(__name__)


@app.get("/profile")
def get_profile():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    try:
        payload = jwt.decode(token, options={"verify_signature": False})
    except jwt.PyJWTError:
        return jsonify(error="invalid token"), 401

    user = find_user_by_id(payload.get("user_id"))
    if user is None:
        return jsonify(error="invalid token"), 401
    return jsonify(user)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5020)

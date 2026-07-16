"""
JWT alg confusion / assinatura fraca — versão segura.

O mesmo token forjado é rejeitado:
    curl -H "Authorization: Bearer <token-forjado>" http://localhost:5021/profile
"""
import jwt
from flask import Flask, jsonify, request

from lab.common.jwt_config import SECRET_KEY, ALGORITHM
from lab.common.mock_data import find_user_by_id

app = Flask(__name__)


@app.get("/profile")
def get_profile():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.PyJWTError:
        return jsonify(error="invalid token"), 401

    user = find_user_by_id(payload.get("user_id"))
    if user is None:
        return jsonify(error="invalid token"), 401
    return jsonify(user)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5021)

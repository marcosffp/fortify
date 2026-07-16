"""
Revogação/Invalidação de JWT ausente — versão segura.

O mesmo token deixa de ser aceito imediatamente após o logout:
    curl -X POST http://localhost:5081/logout -H "Authorization: Bearer <token>"
    curl http://localhost:5081/profile -H "Authorization: Bearer <token>"
"""
import jwt
from flask import Flask, jsonify, request

from lab.common.jwt_config import SECRET_KEY, ALGORITHM
from lab.common.mock_data import find_user_by_id

app = Flask(__name__)

revoked_jtis: set[str] = set()


def _decode_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.PyJWTError:
        return None


@app.post("/logout")
def logout():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    payload = _decode_token(token)
    if payload is not None and "jti" in payload:
        revoked_jtis.add(payload["jti"])
    return jsonify(message="logged out"), 200


@app.get("/profile")
def get_profile():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    payload = _decode_token(token)
    if payload is None or payload.get("jti") in revoked_jtis:
        return jsonify(error="invalid token"), 401

    user = find_user_by_id(payload.get("user_id"))
    if user is None:
        return jsonify(error="invalid token"), 401
    return jsonify(user)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5081)

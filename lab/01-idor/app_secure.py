"""
IDOR — versão segura.

Exemplo de ataque bloqueado:
    curl -H "X-User-Id: 1" http://localhost:5011/notes/2
"""
from flask import Flask, jsonify, request

from lab.common.mock_data import find_note_by_id_for_owner

app = Flask(__name__)


@app.get("/notes/<int:note_id>")
def get_note(note_id: int):
    current_user_id = int(request.headers.get("X-User-Id", 0))
    note = find_note_by_id_for_owner(note_id, current_user_id)
    if note is None:
        return jsonify(error="not found"), 404
    return jsonify(note)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5011)

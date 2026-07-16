"""
Ausência de Row Level Security — versão segura.

A rota usa a mesma consulta desprotegida `find_note_by_id` do lado
vulnerável — a diferença é a segunda camada aplicada depois dela,
simulando uma política de Row Level Security do banco:
    curl -H "X-User-Id: 1" http://localhost:5111/notes/2
"""
from flask import Flask, jsonify, request

from lab.common.mock_data import find_note_by_id

app = Flask(__name__)


def apply_row_level_security(note: dict | None, current_user_id: int) -> dict | None:
    if note is None or note["owner_id"] != current_user_id:
        return None
    return note


@app.get("/notes/<int:note_id>")
def get_note(note_id: int):
    current_user_id = int(request.headers.get("X-User-Id", 0))
    note = find_note_by_id(note_id)
    note = apply_row_level_security(note, current_user_id)
    if note is None:
        return jsonify(error="not found"), 404
    return jsonify(note)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5111)

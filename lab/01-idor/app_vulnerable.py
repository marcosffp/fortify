"""
IDOR — versão vulnerável.

Exemplo de ataque:
    curl http://localhost:5010/notes/2
"""
from flask import Flask, jsonify

from lab.common.mock_data import find_note_by_id

app = Flask(__name__)


@app.get("/notes/<int:note_id>")
def get_note(note_id: int):
    note = find_note_by_id(note_id)
    if note is None:
        return jsonify(error="not found"), 404
    return jsonify(note)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5010)

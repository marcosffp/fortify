"""
Ausência de Row Level Security — versão vulnerável.

Exemplo de ataque (a mesma consulta desprotegida do lado seguro, sem a
segunda camada por trás dela):
    curl -H "X-User-Id: 1" http://localhost:5110/notes/2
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
    app.run(host="0.0.0.0", port=5110)

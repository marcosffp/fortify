"""
Exposição de dados sensíveis — versão segura.

A resposta expõe só o campo mínimo necessário do dono (o nome) — nenhum
outro campo do usuário (email, hash de senha, id) sai por essa rota:
    curl http://localhost:5141/notes/1
"""
from flask import Flask, jsonify

from lab.common.mock_data import find_note_by_id, find_user_by_id

app = Flask(__name__)


@app.get("/notes/<int:note_id>")
def get_note(note_id: int):
    note = find_note_by_id(note_id)
    if note is None:
        return jsonify(error="not found"), 404

    owner = find_user_by_id(note["owner_id"])
    return jsonify(
        id=note["id"],
        title=note["title"],
        content=note["content"],
        owner={"name": owner["name"]},
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5141)

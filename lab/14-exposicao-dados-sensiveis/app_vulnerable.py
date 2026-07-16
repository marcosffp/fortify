"""
Exposição de dados sensíveis — versão vulnerável.

Exemplo de ataque (a resposta inclui o objeto do dono quase completo,
incluindo o hash de senha — nenhum payload especial é necessário):
    curl http://localhost:5140/notes/1
"""
from flask import Flask, jsonify

from lab.common.mock_data import find_note_by_id, find_user_by_id, get_password_hash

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
        owner={
            "id": owner["id"],
            "name": owner["name"],
            "email": owner["email"],
            "password_hash": get_password_hash(owner["id"]),
        },
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5140)

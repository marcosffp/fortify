"""
ID do usuário pelo body — versão vulnerável.

Exemplo de ataque (cria uma nota em nome da vítima, não de quem está logado):
    curl -X POST http://localhost:5100/notes \\
        -H "Content-Type: application/json" \\
        -H "X-User-Id: 1" \\
        -d '{"title": "Nota", "content": "Assunto", "owner_id": 2}'
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

notes = []


@app.post("/notes")
def create_note():
    data = request.get_json()
    current_user_id = int(request.headers.get("X-User-Id", 0))
    note = {
        "id": len(notes) + 1,
        "owner_id": data.get("owner_id", current_user_id),
        "title": data["title"],
        "content": data["content"],
    }
    notes.append(note)
    return jsonify(note), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5100)

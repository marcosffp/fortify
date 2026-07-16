"""
Request Tampering — versão vulnerável.

Exemplo de ataque (dono legítimo reatribui a posse da própria nota):
    curl -X POST http://localhost:5090/notes \\
        -H "Content-Type: application/json" -H "X-User-Id: 1" \\
        -d '{"title": "Nota", "content": "Assunto"}'
    curl -X PATCH http://localhost:5090/notes/1 \\
        -H "Content-Type: application/json" -H "X-User-Id: 1" \\
        -d '{"owner_id": 2}'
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
        "owner_id": current_user_id,
        "title": data["title"],
        "content": data["content"],
    }
    notes.append(note)
    return jsonify(note), 201


@app.patch("/notes/<int:note_id>")
def update_note(note_id: int):
    current_user_id = int(request.headers.get("X-User-Id", 0))
    note = next((n for n in notes if n["id"] == note_id and n["owner_id"] == current_user_id), None)
    if note is None:
        return jsonify(error="not found"), 404

    data = request.get_json()
    if "title" in data:
        note["title"] = data["title"]
    if "content" in data:
        note["content"] = data["content"]
    if "owner_id" in data:
        note["owner_id"] = data["owner_id"]
    return jsonify(note)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5090)

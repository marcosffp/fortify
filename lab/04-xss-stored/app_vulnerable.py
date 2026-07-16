"""
XSS Stored — versão vulnerável.

Exemplo de ataque:
    curl -X POST http://localhost:5040/notes \\
        -H "Content-Type: application/json" \\
        -d '{"title": "Nota", "content": "<img src=x onerror=\\"alert(1)\\">"}'
    curl http://localhost:5040/notes/1
"""
from flask import Flask, Response, jsonify, request

app = Flask(__name__)

notes = []


@app.post("/notes")
def create_note():
    data = request.get_json()
    note = {"id": len(notes) + 1, "title": data["title"], "content": data["content"]}
    notes.append(note)
    return jsonify(note), 201


@app.get("/notes/<int:note_id>")
def render_note(note_id: int):
    note = next((note for note in notes if note["id"] == note_id), None)
    if note is None:
        return jsonify(error="not found"), 404

    html = f"<html><body><h1>{note['title']}</h1><p>{note['content']}</p></body></html>"
    return Response(html, mimetype="text/html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5040)

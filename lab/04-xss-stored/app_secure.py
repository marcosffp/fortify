"""
XSS Stored — versão segura.

O mesmo payload é exibido como texto literal, não como markup:
    curl -X POST http://localhost:5041/notes \\
        -H "Content-Type: application/json" \\
        -d '{"title": "Nota", "content": "<img src=x onerror=\\"alert(1)\\">"}'
    curl http://localhost:5041/notes/1
"""
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

notes = []

NOTE_TEMPLATE = "<html><body><h1>{{ title }}</h1><p>{{ content }}</p></body></html>"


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

    return render_template_string(NOTE_TEMPLATE, title=note["title"], content=note["content"])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5041)

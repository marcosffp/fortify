"""
SQL Injection — versão vulnerável.

Exemplo de ataque (bypassa o escopo por dono e retorna notas de todos os
usuários usando uma condição sempre verdadeira):
    curl -G http://localhost:5050/notes/search \\
        --data-urlencode "owner_id=1" \\
        --data-urlencode "term=x' OR '1'='1' --"
"""
from flask import Flask, jsonify, request

from notes_db import create_notes_connection, rows_to_notes

app = Flask(__name__)
connection = create_notes_connection()


@app.get("/notes/search")
def search_notes():
    owner_id = int(request.args.get("owner_id", 0))
    term = request.args.get("term", "")

    query = f"SELECT id, owner_id, title, content FROM notes WHERE owner_id = {owner_id} AND title LIKE '%{term}%'"
    rows = connection.execute(query).fetchall()

    return jsonify(notes=rows_to_notes(rows))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)

import sqlite3

from lab.common.mock_data import NOTES


def create_notes_connection() -> sqlite3.Connection:
    """Cria uma conexão SQLite em memória com a tabela de notas já populada."""
    connection = sqlite3.connect(":memory:", check_same_thread=False)
    connection.execute(
        "CREATE TABLE notes (id INTEGER PRIMARY KEY, owner_id INTEGER, title TEXT, content TEXT)"
    )
    connection.executemany(
        "INSERT INTO notes (id, owner_id, title, content) VALUES (?, ?, ?, ?)",
        [(note["id"], note["owner_id"], note["title"], note["content"]) for note in NOTES],
    )
    connection.commit()
    return connection


def rows_to_notes(rows: list[tuple]) -> list[dict]:
    """Converte linhas da tabela notes em dicionários serializáveis."""
    return [{"id": row[0], "owner_id": row[1], "title": row[2], "content": row[3]} for row in rows]

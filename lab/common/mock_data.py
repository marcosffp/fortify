USERS = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]

NOTES = [
    {"id": 1, "owner_id": 1, "title": "Lista de compras", "content": "Leite, ovos, pão"},
    {"id": 2, "owner_id": 2, "title": "Senhas do cofre", "content": "Segredo do Bob"},
]


def find_user_by_id(user_id: int) -> dict | None:
    """Retorna o usuário com o ID informado, ou None se não existir."""
    return next((user for user in USERS if user["id"] == user_id), None)


def find_note_by_id(note_id: int) -> dict | None:
    """Retorna a nota com o ID informado, sem checar o dono."""
    return next((note for note in NOTES if note["id"] == note_id), None)


def find_note_by_id_for_owner(note_id: int, owner_id: int) -> dict | None:
    """Retorna a nota com o ID informado apenas se pertencer ao dono informado."""
    return next(
        (note for note in NOTES if note["id"] == note_id and note["owner_id"] == owner_id),
        None,
    )


CREDENTIALS = {
    "alice@example.com": "password123",
    "bob@example.com": "hunter2",
}


def check_password(email: str, password: str) -> bool:
    """Retorna True se a senha informada bate com a senha cadastrada do email."""
    return CREDENTIALS.get(email) == password


PASSWORD_HASHES = {
    1: "482c811da5d5b4bc6d497ffa98491e38",  # hash mockado da senha de Alice
    2: "f3f2fb17a3bf9bb9ae9e2c9dcd8a0b3e",  # hash mockado da senha de Bob
}


def get_password_hash(user_id: int) -> str | None:
    """Retorna o hash de senha mockado do usuário, ou None se não existir."""
    return PASSWORD_HASHES.get(user_id)

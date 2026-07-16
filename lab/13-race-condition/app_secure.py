"""
Race Condition / TOCTOU — versão segura.

A checagem e a escrita são serializadas por um lock — a mesma rajada de
requisições concorrentes do lado vulnerável agora respeita o limite:
    for i in $(seq 1 10); do
        curl -X POST http://localhost:5131/notes/1/share &
    done
    wait
"""
import threading
import time

from flask import Flask, jsonify

from lab.common.mock_data import find_note_by_id

app = Flask(__name__)

SHARE_LIMIT = 3
CHECK_TO_WRITE_DELAY_SECONDS = 0.01

shares_by_note: dict[int, int] = {}
_share_lock = threading.Lock()


@app.post("/notes/<int:note_id>/share")
def share_note(note_id: int):
    note = find_note_by_id(note_id)
    if note is None:
        return jsonify(error="not found"), 404

    with _share_lock:
        current_shares = shares_by_note.get(note_id, 0)
        if current_shares >= SHARE_LIMIT:
            return jsonify(error="share limit reached"), 409

        time.sleep(CHECK_TO_WRITE_DELAY_SECONDS)
        shares_by_note[note_id] = current_shares + 1
        return jsonify(shares=shares_by_note[note_id]), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5131)

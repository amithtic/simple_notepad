# app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

PASSWORD = "xkcd"   # change this
NOTE_FILE = "note.txt"

@app.route("/note", methods=["GET", "POST"])
def note():
    if request.args.get("password") != PASSWORD:
        return jsonify({"error": "wrong password"}), 403

    if request.method == "POST":
        content = request.form.get("content", "")
        with open(NOTE_FILE, "w", encoding="utf-8") as f:
            f.write(content)
        return jsonify({"status": "saved"})

    else:  # GET
        try:
            with open(NOTE_FILE, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            content = ""
        return jsonify({"content": content})
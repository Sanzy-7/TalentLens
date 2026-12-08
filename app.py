from flask import Flask, send_from_directory
from pathlib import Path

BASE = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=str(BASE), static_url_path="")

@app.get("/")
def home():
    return send_from_directory(BASE, "index.html")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

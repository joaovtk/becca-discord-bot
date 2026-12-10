import os
from threading import Thread
from flask import Flask

app = Flask("")

@app.route("/")
def home():
    return "Is Alive"

def _run():
    port = int(os.environ.get("PORT", 8081))
    app.run(host="0.0.0.0", port=port)

def keep_alive():
    t = Thread(target=_run, daemon=True)
    t.start()

from flask import Flask
import logging
import os

app = Flask(__name__)

log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

VERSION = os.getenv("VERSION", "3.0.0")

@app.route("/")
def home():
    return f"""
    <h1>HELLO PYTHON</h1>
    <h1>Version: {VERSION}</h1>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

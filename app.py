# app.py
from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Vulnerable Docker Lab"

# 🔥 Command Injection
@app.route("/run")
def run():
    cmd = request.args.get("cmd")
    if not cmd:
        return "No command provided", 400
    return os.popen(cmd).read()
# 🔥 File Read (LFI)
@app.route("/read")
def read():
    file = request.args.get("file")
    with open(file, "r") as f:
        return f.read()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

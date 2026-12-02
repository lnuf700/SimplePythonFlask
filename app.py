import socket
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    hostname = socket.gethostname()
    return f"Hello! This Python application is running inside container, Implemented by FAISAL: {hostname}\n"

if __name__ == "__main__":
    # 0.0.0.0 makes the server accessible outside the container
    app.run(host="0.0.0.0", port=5000)

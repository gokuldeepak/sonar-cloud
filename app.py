from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hello():
    return "Hello, World!"


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/greet/<name>")
def greet(name):
    return jsonify(message=f"Hello, {name}!")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

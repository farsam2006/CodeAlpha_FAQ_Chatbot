from flask import Flask, jsonify, render_template, request
from chatbot import get_answer

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    message = request.json.get("message", "")
    return jsonify({"reply": get_answer(message)})


if __name__ == "__main__":
    app.run(debug=True, port=5001)
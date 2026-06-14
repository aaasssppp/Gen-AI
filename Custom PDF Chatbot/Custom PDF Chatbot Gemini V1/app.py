from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

from rag import ask_pdf

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    question = request.json["message"]

    answer = ask_pdf(question)

    return jsonify({
        "response": answer
    })


if __name__ == "__main__":
    app.run(debug=True)
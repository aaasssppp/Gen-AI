from flask import Flask, render_template, request, jsonify
import os

from rag import ask_pdf, build_index

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    question = request.json["message"]
    answer = ask_pdf(question)
    return jsonify({"response": answer})


@app.route("/upload", methods=["POST"])
def upload_pdf():
    pdf = request.files["pdf"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], pdf.filename)
    pdf.save(filepath)

    # Only embed the newly uploaded file, not all previous ones
    build_index(filepath)

    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True)
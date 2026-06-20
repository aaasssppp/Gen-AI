import os
import re
import numpy as np
import faiss

from flask import Flask, render_template, request, redirect
from PyPDF2 import PdfReader
from dotenv import load_dotenv
from google import genai
from langchain_text_splitters import CharacterTextSplitter


# =========================
# Configuration
# =========================

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

DATA_DIR = "__data__"

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

app = Flask(__name__)

vectorstore = None
chat_history = []
rubric_text = ""
text_chunks_global = []


# =========================
# Message Classes
# =========================

class HumanMessage:
    def __init__(self, content):
        self.content = content

    def __repr__(self):
        return f"HumanMessage(content={self.content})"


class AIMessage:
    def __init__(self, content):
        self.content = content

    def __repr__(self):
        return f"AIMessage(content={self.content})"


# =========================
# PDF Processing
# =========================

def get_pdf_text(pdf_docs):
    text = ""

    for pdf in pdf_docs:
        filename = os.path.join(DATA_DIR, pdf.filename)

        pdf_text = ""

        pdf_reader = PdfReader(pdf)

        for page in pdf_reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text
                pdf_text += page_text

        with open(filename, "w", encoding="utf-8") as file:
            file.write(pdf_text)

    return text


def get_text_chunks(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    return text_splitter.split_text(text)


# =========================
# Vector Store Creation
# =========================

def get_vectorstore(text_chunks):
    global text_chunks_global

    text_chunks_global = text_chunks

    embeddings = []

    for chunk in text_chunks:
        response = client.models.embed_content(
            model="models/gemini-embedding-001",
            contents=chunk
        )

        embeddings.append(
            response.embeddings[0].values
        )

    vectors = np.array(
        embeddings,
        dtype=np.float32
    )

    index = faiss.IndexFlatL2(
        vectors.shape[1]
    )

    index.add(vectors)

    return index


# =========================
# Retrieval
# =========================

def retrieve_context(query, index, k=5):

    response = client.models.embed_content(
        model="models/gemini-embedding-001",
        contents=query
    )

    query_embedding = np.array(
        [response.embeddings[0].values],
        dtype=np.float32
    )

    k = min(k, len(text_chunks_global))

    distances, indices = index.search(
        query_embedding,
        k
    )

    chunks = []

    for idx in indices[0]:
        if idx < len(text_chunks_global):
            chunks.append(text_chunks_global[idx])

    print("\nQUESTION:", query)
    print("\nINDICES:", indices[0])

    for idx in indices[0]:
        print("\nRETRIEVED CHUNK:")
        print(text_chunks_global[idx][:500])

    return "\n\n".join(chunks)


# =========================
# PDF Chat
# =========================

def ask_pdf_question(question):

    context = retrieve_context(
        question,
        vectorstore
    )

    prompt = f"""
You are a helpful PDF assistant.

Use ONLY the supplied context to answer.

If the answer cannot be found in the context,
reply exactly:

I could not find this information in the uploaded PDFs.

Context:
{context}

Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# =========================
# Essay Grading
# =========================

def _grade_essay(essay):

    prompt = f"""
You are a Chinese essay grading assistant.

Grade the essay according to the rubric.

Respond entirely in Chinese.

Rubric:
{rubric_text}

Essay:
{essay}

Provide:
1. Score
2. Strengths
3. Weaknesses
4. Suggestions for Improvement
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    data = response.text

    data = re.sub(r"\n", "<br>", data)

    return data


def extract_text_from_pdf(pdf_file):

    pdf_reader = PdfReader(pdf_file)

    text = ""

    for page in pdf_reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


# =========================
# Routes
# =========================

@app.route('/')
def home():
    return render_template('new_home.html')


@app.route('/pdf_chat', methods=['GET', 'POST'])
def pdf_chat():
    return render_template('new_pdf_chat.html')


@app.route('/process', methods=['POST'])
def process_documents():

    global vectorstore

    pdf_docs = request.files.getlist('pdf_docs')

    if not pdf_docs:
        return redirect('/pdf_chat')

    raw_text = get_pdf_text(pdf_docs)
    print("=" * 50)
    print("RAW TEXT SAMPLE:")
    print(raw_text[:1000])
    print("=" * 50)

    if not raw_text.strip():
        return redirect('/pdf_chat')

    text_chunks = get_text_chunks(raw_text)
    print(f"Total Chunks: {len(text_chunks)}")

    for i in range(min(3, len(text_chunks))):
        print(f"\nChunk {i}")
        print(text_chunks[i][:500])

    vectorstore = get_vectorstore(text_chunks)

    return redirect('/chat')


@app.route('/chat', methods=['GET', 'POST'])
def chat():

    global vectorstore
    global chat_history

    if request.method == 'POST':

        user_question = request.form['user_question']

        if vectorstore is None:

            answer = "Please upload PDF documents first."

        else:

            answer = ask_pdf_question(
                user_question
            )

        chat_history.append(
            HumanMessage(user_question)
        )

        chat_history.append(
            AIMessage(answer)
        )

    return render_template(
        'new_chat.html',
        chat_history=chat_history
    )


@app.route('/essay_rubric', methods=['GET', 'POST'])
def essay_rubric():
    return render_template('new_essay_rubric.html')


@app.route('/essay_grading', methods=['GET', 'POST'])
def essay_grading():

    global rubric_text

    result = None
    text = ""

    if request.method == 'POST':

        if request.form.get('essay_rubric'):

            rubric_text = request.form.get(
                'essay_rubric'
            )

            return render_template(
                'new_essay_grading.html'
            )

        if request.files.get('file') and \
           request.files['file'].filename:

            pdf_file = request.files['file']

            text = extract_text_from_pdf(
                pdf_file
            )

            result = _grade_essay(text)

        else:

            text = request.form.get(
                'essay_text',
                ''
            )

            if text.strip():
                result = _grade_essay(text)

    return render_template(
        'new_essay_grading.html',
        result=result,
        input_text=text
    )


# =========================
# Main
# =========================

if __name__ == '__main__':
    app.run(debug=True)
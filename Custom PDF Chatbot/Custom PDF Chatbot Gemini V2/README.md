# Custom PDF Chatbot using Gemini AI

## Overview

The Custom PDF Chatbot is an AI-powered application that allows users to upload PDF documents and ask questions based on the content of those documents. The system uses Google's Gemini Embedding Model for semantic understanding, Pinecone Vector Database for efficient similarity search, and Gemini Generative AI for answering user queries.

The application extracts text from uploaded PDFs, converts the text into vector embeddings, stores them in FAISS/Pinecone, and retrieves the most relevant content when a user asks a question.

---

## Features

* Upload one or multiple PDF documents
* Automatic text extraction from PDFs
* Text chunking for efficient processing
* Semantic search using vector embeddings
* Context-aware question answering
* Interactive web-based chat interface
* Fast retrieval using FAISS/Pinecone Vector Database
* Powered by Google Gemini AI

---

## System Architecture

PDF Upload
↓
Text Extraction
↓
Text Chunking
↓
Gemini Embeddings Generation
↓
Pinecone Vector Storage
↓
User Query
↓
Query Embedding Generation
↓
Similarity Search in Pinecone
↓
Relevant Context Retrieval
↓
Gemini Response Generation
↓
Answer Displayed to User

---

## Workflow

### Document Processing Phase

1. User uploads one or more PDF files.
2. Text is extracted from each PDF.
3. Extracted text is divided into smaller chunks.
4. Gemini Embedding Model generates vector embeddings for every chunk.
5. Embeddings and metadata are stored in FAISS/Pinecone Vector Database.

### Question Answering Phase

1. User enters a question.
2. The question is converted into an embedding vector.
3. Pinecone performs similarity search.
4. Most relevant text chunks are retrieved.
5. Retrieved context is sent to Gemini LLM.
6. Gemini generates an answer based on the retrieved context.
7. Response is displayed in the chatbot interface.

---

## Technologies Used

### Programming Language

* Python

### Frontend

* HTML
* CSS
* JavaScript

### Backend

* Flask

### AI & Machine Learning

* Google Gemini 2.5 Flash
* Gemini Embedding Model

### Vector Database

* Pinecone

### PDF Processing

* PyPDF2

### Environment Management

* Python Virtual Environment (venv)

### Dependency Management

* pip
* requirements.txt

---

## Project Structure
```text
project/
│
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
│
├── templates/
│ └── index.html
│
├── static/
│ ├── style.css
│ └── script.js
│
├── uploads/
│ └── PDFs
│
└── FAISS vector_store/
└── Pinecone Data
```
---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd project-folder
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a .env file and add:

```env
GOOGLE_API_KEY=your_google_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

### Run Application

```bash
python app.py
```

---

## Future Enhancements

* Multi-PDF comparison
* Chat history storage
* User authentication
* PDF summarization
* Citation-based answers
* Voice input support
* Support for DOCX and TXT files

---

## Author

Syam Prasad

Associate Software Engineer

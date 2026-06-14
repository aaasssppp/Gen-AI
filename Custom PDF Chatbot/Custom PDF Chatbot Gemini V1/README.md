# Custom PDF Chatbot using Gemini AI

## Overview

This project is an AI-powered PDF Chatbot that allows users to ask questions about documents that have already been processed and stored in the system.

The chatbot uses Google's Gemini Embedding Model to convert document text into vector embeddings and stores them in Pinecone Vector Database. When a user asks a question, the system retrieves the most relevant document sections and uses Gemini AI to generate an accurate answer based on the stored knowledge.

This implementation does not support PDF uploads through the user interface. All PDFs are processed and indexed beforehand by the developer.

---

## Features

* Chat with preloaded PDF documents
* Semantic search using vector embeddings
* Context-aware responses
* Fast document retrieval using Pinecone
* User-friendly web interface
* Powered by Google Gemini AI
* Retrieval-Augmented Generation (RAG) architecture

---

## System Architecture

Preloaded PDFs
↓
Text Extraction
↓
Text Chunking
↓
Gemini Embedding Generation
↓
Pinecone Vector Storage

User Question
↓
Question Embedding
↓
Similarity Search in Pinecone
↓
Relevant Context Retrieval
↓
Gemini AI Response Generation
↓
Answer Displayed

---

## Workflow

### Data Preparation Phase

1. PDF documents are added to the project by the developer.
2. Text is extracted from each PDF.
3. Extracted text is divided into smaller chunks.
4. Gemini Embedding Model generates vector embeddings for each chunk.
5. Embeddings are stored in Pinecone Vector Database.

### Question Answering Phase

1. User enters a question through the chatbot interface.
2. The question is converted into an embedding vector.
3. Pinecone searches for similar document chunks.
4. Relevant chunks are retrieved.
5. Retrieved content is sent to Gemini AI.
6. Gemini generates a context-aware response.
7. The answer is displayed to the user.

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

### Artificial Intelligence

* Google Gemini 2.5 Flash
* Gemini Embedding Model

### Vector Database

* Pinecone

### PDF Processing

* PyPDF2

### Dependency Management

* pip
* requirements.txt

### Environment Management

* Python Virtual Environment (venv)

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
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── pdfs/
│   └── Preloaded PDF Files
│
└── vector_store/
    └── Pinecone Index Data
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

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

### Run Application

```bash
python app.py
```

---

## How to Use

1. Start the Flask application.
2. Open the chatbot in your browser.
3. Ask questions related to the preloaded PDF documents.
4. The chatbot retrieves relevant information and generates responses using Gemini AI.

---

## Future Enhancements

* PDF upload functionality
* Chat history storage
* Multi-document search
* User authentication
* Source citations in responses
* Conversation memory
* Voice-based interaction

---

## Author

Syam Prasad

Associate Software Engineer

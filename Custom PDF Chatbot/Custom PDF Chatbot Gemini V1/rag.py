from google import genai
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.language_models.llms import LLM

from typing import Optional, List, Any
import os
from dotenv import load_dotenv

# -------------------
# CONFIG
# -------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

# -------------------
# LLM
# -------------------

class GeminiLLM(LLM):
    api_key: str
    model: str = "gemini-2.5-flash"

    _client: Any = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._client = genai.Client(api_key=self.api_key)

    @property
    def _llm_type(self):
        return "gemini"

    def _call(self, prompt: str,
              stop: Optional[List[str]] = None,
              **kwargs):

        response = self._client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text


# -------------------
# EMBEDDINGS
# -------------------

class GeminiEmbeddings(Embeddings):

    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)

    def embed_documents(self, texts):

        vectors = []

        for text in texts:

            response = self.client.models.embed_content(
                model="models/gemini-embedding-001",
                contents=text
            )

            vectors.append(
                response.embeddings[0].values
            )

        return vectors

    def embed_query(self, text):

        response = self.client.models.embed_content(
            model="models/gemini-embedding-001",
            contents=text
        )

        return response.embeddings[0].values


llm = GeminiLLM(api_key=GEMINI_API_KEY)
embeddings = GeminiEmbeddings(api_key=GEMINI_API_KEY)

# -------------------
# LOAD PDF
# -------------------

loader = PyPDFLoader("pdfs/RAGPaper.pdf")

pages = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(pages)

# db = FAISS.from_documents(
#     chunks,
#     embeddings
# )

# Loading existing index in flask
db = FAISS.from_documents(
    chunks,
    embeddings
)

db.save_local("faiss_index")

retriever = db.as_retriever(
    search_kwargs={"k": 4}
)

# -------------------
# RAG CHAIN
# -------------------

def format_docs(docs):
    return "\n\n".join(
        doc.page_content
        for doc in docs
    )

qa_prompt = PromptTemplate.from_template(
"""
Answer using only the context.

Context:
{context}

Question:
{question}

Answer:
"""
)

rag_chain = (
    RunnablePassthrough.assign(
        context=lambda x:
        format_docs(
            retriever.invoke(x["question"])
        )
    )
    | qa_prompt
    | llm
    | StrOutputParser()
)

# -------------------
# CHAT FUNCTION
# -------------------

def ask_pdf(question):

    return rag_chain.invoke(
        {"question": question}
    )
from rag import embeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

loader = PyPDFLoader("pdfs/RAGPaper.pdf")

pages = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(pages)

db = FAISS.from_documents(
    chunks,
    embeddings
)

db.save_local("faiss_index")

print("Index saved")
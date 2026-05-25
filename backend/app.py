from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama
from langchain.chains import RetrievalQA

# =========================
# LOAD PDF DOCUMENTS
# =========================
loader = PyPDFDirectoryLoader("../reports")
docs = loader.load()

print(f"\n✅ Loaded {len(docs)} pages from reports")

# =========================
# SPLIT DOCUMENTS INTO CHUNKS
# =========================
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

documents = splitter.split_documents(docs)

print(f"✅ Created {len(documents)} chunks")

# =========================
# CREATE EMBEDDINGS
# =========================
# IMPORTANT:
# Use embedding model for vector embeddings
embedding = OllamaEmbeddings(
    model="nomic-embed-text"
)

print("✅ Embedding model loaded")

# =========================
# STORE IN CHROMADB
# =========================
vectordb = Chroma.from_documents(
    documents=documents,
    embedding=embedding,
    persist_directory="./db"
)

print("✅ ChromaDB vector database created")

# =========================
# CREATE RETRIEVER
# =========================
retriever = vectordb.as_retriever()

print("✅ Retriever initialized")

# =========================
# LOAD CHAT MODEL
# =========================
llm = ChatOllama(
    model="phi3"
)

print("✅ LLM model loaded")

# =========================
# CREATE RAG QA CHAIN
# =========================
qa = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever
)

print("\n🚀 AI Healthcare RAG Chatbot Ready!")

# =========================
# CHAT LOOP
# =========================
while True:

    query = input("\n🩺 Ask Question: ")

    if query.lower() == "exit":
        print("\n👋 Exiting chatbot...")
        break

    try:
        result = qa.run(query)

        print("\n🤖 Answer:")
        print(result)

    except Exception as e:
        print("\n❌ Error:")
        print(e)
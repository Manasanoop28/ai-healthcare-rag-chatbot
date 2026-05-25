# 🩺 AI Healthcare RAG Chatbot

AI-powered Healthcare RAG (Retrieval-Augmented Generation) chatbot built using Ollama, LangChain, ChromaDB, and Streamlit for intelligent medical report analysis and contextual question answering.

---

# 🚀 Features

- 📄 PDF Medical Report Analysis
- 🧠 Retrieval-Augmented Generation (RAG)
- 🤖 Local LLM using Ollama
- 🔍 Semantic Search using Embeddings
- 🗂️ ChromaDB Vector Database
- 💬 AI-powered Medical Q&A
- ⚡ Streamlit Interactive UI
- 🔒 Fully Local & Private AI Workflow

---

# 🧠 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Ollama | Local LLM Runtime |
| Phi3 | Chat Model |
| Nomic Embed | Embedding Model |
| LangChain | RAG Pipeline |
| ChromaDB | Vector Database |
| Streamlit | Frontend UI |

---

# 📂 Project Structure

```bash
AI-Health-RAG
│
├── backend
│   ├── app.py
│   ├── streamlit_app.py
│   └── db
│
├── reports
│   └── medical_reports.pdf
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-healthcare-rag-chatbot.git
```

## 2️⃣ Navigate to Project

```bash
cd AI-Health-RAG
```

## 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

## 4️⃣ Activate Virtual Environment

### Windows PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🤖 Install Ollama Models

## Pull Chat Model

```bash
ollama pull phi3
```

## Pull Embedding Model

```bash
ollama pull nomic-embed-text
```

---

# 🚀 Run Application

```bash
cd backend
python app.py
```

OR

```bash
streamlit run streamlit_app.py
```

---

# 🧪 Sample Questions

- Summarize this medical report
- What abnormalities are present?
- Does the patient show diabetic symptoms?
- What are the cholesterol levels?

---

# 🔥 Future Enhancements

- Multi-PDF Upload
- Authentication System
- Cloud Deployment
- Medical Recommendation Engine
- Voice-based AI Assistant
- Doctor Discovery System

---

# 👨‍💻 Author

Manas Thumu

AI & Full Stack Developer

---

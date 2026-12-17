# 📚 ASTU Study Companion

### AI-Powered Academic Study Assistant

ASTU Study Companion is a locally running AI academic assistant designed to help ASTU students understand their lecture materials through **Retrieval-Augmented Generation (RAG)** and AI Agent technology.

The system retrieves relevant information from uploaded ASTU lecture documents and uses a local language model to generate answers and explanations.

## ✨ Features

- **RAG Integration:** Retrieves relevant information from ASTU lecture materials.
- **AI Agent Mode:** Uses an AI agent to understand requests and select appropriate tools.
- **Academic Assistance:** Provides explanations of concepts from lecture notes.
- **Conversation Context:** Maintains context across questions.
- **Study Progress:** Supports reading and saving quiz progress, with confirmation before saving.
- **Local AI Processing:** Uses Ollama to run the language model locally.

## 🛠️ Technologies Used

- Python
- LlamaIndex
- Ollama
- Llama 3.2 (1B)
- Hugging Face Embeddings
- BAAI/bge-small-en-v1.5

## 📂 Project Structure

```text
ASTU_Study_Companion/
│
├── data/                 # ASTU lecture documents
├── storage/              # Saved vector index
├── src/
│   ├── retrieval.py      # RAG retrieval system
│   ├── rag_backend.py    # RAG backend
│   └── study_agent.py    # AI agent and tools
│
├── agent_app.py          # Terminal Agent Mode
├── app.py                # Original RAG application
├── requirements.txt      # Python dependencies
├── progress.json         # Saved study progress (created when needed)
└── README.md
```

## ⚙️ Installation and Setup

### 1. Install Python

Install Python and create a virtual environment inside the project folder.

### 2. Activate the environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Install Ollama

Install Ollama and make sure the required model is available:

```powershell
ollama pull llama3.2:1b
```

### 5. Run Agent Mode

Start the application:

```powershell
python agent_app.py
```

Wait until the ASTU knowledge base and agent tools finish loading.

## 💬 Example Questions

- What is a signal according to my ASTU lecture notes?
- Explain continuous-time and discrete-time signals.
- Give examples of signals.
- Explain a topic in three simple sentences.
- Show my saved study progress.

## 🎯 Project Objective

The main objective is to develop an AI-powered academic assistant that helps students interact with their lecture materials, retrieve relevant information, and understand difficult academic concepts more easily.

## 🔮 Future Improvements

- Improve answer accuracy and relevance.
- Strengthen conversation memory.
- Improve AI tool selection.
- Add a more advanced user interface.
- Improve study progress tracking.

## 👨‍💻 Project

**ASTU Study Companion**

An academic AI assistant built using Retrieval-Augmented Generation and AI Agent technology.

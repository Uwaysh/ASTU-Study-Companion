
# ASTU Study Companion

## 1. Project Overview

ASTU Study Companion is a Retrieval-Augmented Generation (RAG) application designed to help students study using their lecture materials.

It retrieves relevant information from uploaded academic documents and generates answers using a locally running language model.

## 2. Technologies Used

- Python
- LlamaIndex
- Ollama
- Llama 3.2 1B
- Hugging Face
- BAAI/bge-small-en-v1.5
- PyTorch

## 3. Main Features

- PDF and PowerPoint document ingestion
- Text extraction and chunking
- Semantic search using embeddings
- Persistent vector indexing
- Context-based AI answer generation
- Source document and page references
- Retrieval evaluation

## 4. RAG Architecture

1. Document loading
2. Text extraction
3. Text chunking
4. Embedding generation
5. Vector indexing
6. Persistent storage
7. Semantic retrieval
8. Answer generation
9. Source attribution
10. Retrieval evaluation

## 5. Project Structure

- data/: Academic lecture documents
- storage/: Persisted vector index
- src/: Retrieval, evaluation, and testing modules
- app.py: Main application
- requirements.txt: Python dependencies

## 6. Installation

Install Python and Ollama.

Install Python dependencies:

pip install -r requirements.txt

Download the language model:

ollama pull llama3.2:1b

Download the embedding model automatically by running the application.

## 7. Running the Application


## 7. Running the Application

### Start the RAG backend and Streamlit frontend

Make sure Ollama is installed and the model is available:

```bash
ollama pull llama3.2:1b
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
python -m streamlit run streamlit_app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```


## 8. Running Retrieval Evaluation

python -m src.evaluation

## 9. Conclusion

The ASTU Study Companion demonstrates how Retrieval-Augmented Generation can connect academic documents with a local language model to provide document-grounded study assistance.
## Running the Streamlit Web App

### Requirements
- Python 3.14
- Ollama installed
- The `llama3.2:1b` model downloaded
- Project dependencies installed

### Installation

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

### Start the application

Run:

```powershell
python -m streamlit run streamlit_app.py
```

Open the local URL shown in the terminal, usually:

`http://localhost:8501`

### Lecture Materials

Place your PDF and PPTX lecture materials inside the `data` folder.

The application uses the RAG index to retrieve relevant lecture information and generate answers.

### Project Structure

- `app.py` — RAG index creation and loading
- `streamlit_app.py` — Streamlit user interface
- `src/rag_backend.py` — Backend functions
- `src/retrieval.py` — Retrieval and prompt configuration
- `src/evaluation.py` — Retrieval evaluation
- `data/` — Lecture materials
- `storage/` — Persisted RAG index

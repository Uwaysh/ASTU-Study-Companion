# ASTU Study Companion

## 1. Project Overview

ASTU Study Companion is an AI-powered academic study assistant that combines **Retrieval-Augmented Generation (RAG)** and **AI Agent technology** to help students study using their university lecture materials.

The system retrieves relevant information from uploaded academic documents and generates answers using a locally running language model through Ollama.

The project includes an original RAG-based application with a Streamlit web interface and an AI Study Agent that provides an interactive terminal-based experience.

## 2. Technologies Used

- Python
- LlamaIndex
- Ollama
- Llama 3.2 1B
- Hugging Face
- BAAI/bge-small-en-v1.5
- PyTorch
- Streamlit

## 3. Main Features

### RAG Features

- PDF and PowerPoint document ingestion
- Text extraction and chunking
- Semantic search using embeddings
- Persistent vector indexing
- Context-based AI answer generation
- Source document and page references
- Retrieval evaluation

### AI Agent Features

- Ask questions about ASTU lecture materials
- Receive simple academic explanations
- Ask follow-up questions
- Use tools to retrieve relevant lecture information
- Check saved study progress
- Interactive terminal-based interface

## 4. RAG Architecture

The RAG system follows these steps:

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

## 5. AI Agent Architecture

The AI Agent extends the existing RAG system using LlamaIndex Agent workflows.

Its main components include:

1. User question input
2. Agent reasoning and tool selection
3. Retrieval of relevant ASTU lecture information
4. Context-based answer generation
5. Follow-up conversation support
6. Study progress retrieval

The Agent uses the existing academic knowledge base instead of requiring a completely separate document index.

## 6. Project Structure

```text
ASTU_Study_Companion/
│
├── data/                    # Academic lecture documents
├── storage/                 # Persisted vector index
│
├── src

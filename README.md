# Document RAG System

An offline AI system that allows users to upload documents (PDF, PPTX, DOCX)
and ask questions grounded in the uploaded content using Retrieval-Augmented Generation (RAG).

## Features
- Supports PDF, PPTX, DOCX
- Chunking + embeddings + FAISS
- Local LLM using Ollama
- Simple Streamlit UI
- Fully offline

## How to Run

```bash
pip install -r requirements.txt
ollama pull phi3
streamlit run app.py

import streamlit as st
from loaders import load_document
from rag import build_vector_store, ask_question

st.set_page_config(page_title="Document RAG System", layout="wide")

st.title("📄 Document RAG System")
st.write("Upload PDF, PPTX, or DOCX files and ask questions about them.")

uploaded_files = st.file_uploader(
    "Upload documents",
    type=["pdf", "pptx", "docx"],
    accept_multiple_files=True
)

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if uploaded_files:
    all_docs = []

    for uploaded_file in uploaded_files:
        docs = load_document(uploaded_file)
        all_docs.extend(docs)

    st.session_state.vectorstore = build_vector_store(all_docs)
    st.success("Documents indexed successfully!")

question = st.text_input("Ask a question")

if question and st.session_state.vectorstore:
    with st.spinner("Thinking..."):
        answer = ask_question(st.session_state.vectorstore, question)

    st.markdown("### Answer")
    st.write(answer)

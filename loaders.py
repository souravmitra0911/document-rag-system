from langchain_community.document_loaders import PyPDFLoader
#from langchain.schema import Document
from langchain_core.documents import Document
from pptx import Presentation
from docx import Document as DocxDocument
import tempfile
import os


def load_pdf(file_path):
    loader = PyPDFLoader(file_path)
    return loader.load()


def load_pptx(file_path):
    presentation = Presentation(file_path)
    docs = []

    for slide in presentation.slides:
        slide_text = []
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                slide_text.append(shape.text)

        if slide_text:
            docs.append(Document(page_content="\n".join(slide_text)))

    return docs


def load_docx(file_path):
    doc = DocxDocument(file_path)
    text = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
    return [Document(page_content=text)]


def load_document(uploaded_file):
    suffix = uploaded_file.name.split(".")[-1].lower()

    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{suffix}") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    if suffix == "pdf":
        docs = load_pdf(temp_path)
    elif suffix == "pptx":
        docs = load_pptx(temp_path)
    elif suffix == "docx":
        docs = load_docx(temp_path)
    else:
        raise ValueError("Unsupported file format")

    os.remove(temp_path)
    return docs

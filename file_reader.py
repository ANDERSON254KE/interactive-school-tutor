import fitz
from docx import Document
from openpyxl import load_workbook
from pptx import Presentation

def read_pdf(path):
    """Reads in a PDF and returns the text content of the document"""
    doc = fitz.open(path)
    return "\n".join([page.get_text() for page in doc])

def read_word(path):
    """Reads in a Word document and returns the text content of the document"""
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

def read_excel(path):
    """Reads in an Excel document and returns the text content of the document"""
    wb = load_workbook(path)
    text = ""
    for sheet in wb:
        for row in sheet.iter_rows(values_only=True):
            text += " ".join([str(cell) if cell else "" for cell in row]) + "\n"
    return text

def read_ppt(path):
    """Reads in a PowerPoint document and returns the text content of the document"""
    prs = Presentation(path)
    text = ""
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text

def load_file(filepath):
    """Loads in a file and returns its text content"""
    if filepath.endswith(".pdf"):
        return read_pdf(filepath)
    elif filepath.endswith(".docx"):
        return read_word(filepath)
    elif filepath.endswith(".xlsx"):
        return read_excel(filepath)
    elif filepath.endswith(".pptx"):
        return read_ppt(filepath)
    else:
        return "Unsupported file type"


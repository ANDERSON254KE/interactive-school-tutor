import os
import fitz  # PyMuPDF
import docx
import pandas as pd
from pptx import Presentation

def extract_text_from_pdf(filepath):
    doc = fitz.open(filepath)
    return "\n".join([page.get_text() for page in doc])

def extract_text_from_docx(filepath):
    doc = docx.Document(filepath)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text_from_pptx(filepath):
    ppt = Presentation(filepath)
    text = ""
    for slide in ppt.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text
def extract_text_from_excel(filepath):
    try:
        df = pd.read_excel(filepath, sheet_name=None)
        text = ""
        for sheet, data in df.items():
            text += f"\nSheet: {sheet}\n" + data.to_string()
        return text
    except Exception as e:
        return f"Error reading Excel: {e}"

def load_all_documents(folder="documents"):
    supported = {".pdf", ".docx", ".pptx", ".xlsx"}
    full_text = ""

    for filename in os.listdir(folder):
        if not filename.endswith(tuple(supported)):
            continue       
        print(f"📄 Loading: {filename}") 
        filepath = os.path.join(folder, filename)
        ext = os.path.splitext(filename)[1].lower()

        try:
            if ext == ".pdf":
                full_text += extract_text_from_pdf(filepath)
            elif ext == ".docx":
                full_text += extract_text_from_docx(filepath)
            elif ext == ".pptx":
                full_text += extract_text_from_pptx(filepath)
            elif ext == ".xlsx":
                full_text += extract_text_from_excel(filepath)
            else:
                print(f"⚠️ Skipped unsupported file: {filename}")
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")

    return full_text


import pdfplumber
import os

def extract_text(file_path):
    """
    Extracts text from PDF or TXT files.
    """
    if file_path.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.lower().endswith(".txt"):
        return read_text_file(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path}")

def extract_text_from_pdf(pdf_path):
    """
    Extracts all text from a PDF file.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Resume not found at: {pdf_path}")
    
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()

def read_text_file(file_path):
    """
    Reads a standard text file (useful for JD or local testing).
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found at: {file_path}")
        
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read().strip()

if __name__ == "__main__":
    # Quick test if run directly
    print("Parser module ready.")

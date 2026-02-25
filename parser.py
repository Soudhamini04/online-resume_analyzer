import PyPDF2
import docx
import os


def extract_text(file):
    """
    Extract text from PDF or DOCX file.
    Works with file path or file object.
    """

    # If input is a file path string
    if isinstance(file, str):
        filename = file.lower()

        if filename.endswith(".pdf"):
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            return text

        elif filename.endswith(".docx"):
            doc = docx.Document(file)
            text = "\n".join([para.text for para in doc.paragraphs])
            return text

    # If input is file object (Flask upload later)
    else:
        filename = file.name.lower()

        if filename.endswith(".pdf"):
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            return text

        elif filename.endswith(".docx"):
            doc = docx.Document(file)
            text = "\n".join([para.text for para in doc.paragraphs])
            return text

    return "Unsupported file format"
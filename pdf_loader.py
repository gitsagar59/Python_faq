from pypdf import PdfReader
from chunker import chunk_text

def load_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text_parts = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            text_parts.append(text)

    # return ("\n").join(text_parts)
    full_text = "\n".join(text_parts)
    chunks = chunk_text(full_text, 100, 20)

    return chunks
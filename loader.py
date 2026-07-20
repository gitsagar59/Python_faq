from pathlib import Path
from pdf_loader import load_pdf
import json

BASE_URL = Path(__file__).parent
filepath = BASE_URL / "knowledge"

def load_knowledge():
    knowledge = []
    pdf_chunks = []

    for file in filepath.iterdir():
        if file.suffix == '.json':
            with open(file, encoding="utf-8") as json_file:
                data = json.load(json_file)
                knowledge.extend(data)
        elif file.suffix == '.pdf':
            pdf_text = load_pdf(file)
            print(pdf_text)
            pdf_chunks.extend(pdf_text)
            print(f"Loaded {len(pdf_text)} pdf_text from {file.name}")

            # print("\n===== PDF CONTENT =====")
            # print(pdf_text)
            # print("=======================\n")
        
    return knowledge, pdf_chunks

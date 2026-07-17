from pathlib import Path
import json

BASE_URL = Path(__file__).parent
filepath = BASE_URL / "knowledge"

def load_knowledge():
    knowledge = []

    for file in filepath.iterdir():
        if file.suffix == '.json':
            with open(file, encoding="utf-8") as json_file:
                data = json.load(json_file)
                knowledge.extend(data)
    return knowledge

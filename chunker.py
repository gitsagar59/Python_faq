def chunk_text(text, chunk_size, overlap):
    words = text.split()
    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(words), step):
        chunk = words[ i:i+chunk_size ]
        if not chunk:
            break
        chunks.append(" ".join(chunk))
        
    return chunks


# print(chunk_text("hello my name is sagar and i am an engineer working in nagpur", 3, 2))

from utils import clean_text, STOP_WORDS
from search import similarity_score

def search_chunks(chunks, user_question):
    best_chunk = None
    best_score = 0

    for chunk in chunks:
        score = similarity_score(chunk, user_question)
        if score > best_score:
            best_score = score
            best_chunk = chunk

    return best_chunk

# chunks = [
#     "Artificial Intelligence is the simulation of human intelligence",
#     "Machine Learning is a subset of AI",
#     "Deep Learning uses neural networks"
# ]

# print(search_chunks(chunks, "What is machine learning?"))
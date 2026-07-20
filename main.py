from utils import clean_text
from search import find_best_match
from loader import load_knowledge
from chunk_search import search_chunks

knowledge, pdf_chunks = load_knowledge()

print(len(knowledge))
print(len(pdf_chunks))

print("================= FAQ ===================")

# for index, item in enumerate(knowledge, start = 1):
#     print(f"{index}. {item['question']}")

while True:
    user_question = input("\nAsk me a question: ")

    if not user_question.strip():
        print("\nBot: Please ask a valid question.")
        continue

    if clean_text(user_question) in ["exit", "quit", "bye"]:
        print("\nBot: Goodbye!")
        break

    answer = find_best_match(knowledge, user_question)

    if answer:
        print("\nBot:", answer)

    else:
        chunk = search_chunks(pdf_chunks, user_question)

        if chunk:
            print("\nBot (From Pdf): ")
            print(chunk)
        else:
            print("\nBot: Sorry, I don't know the answer.")
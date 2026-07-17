from utils import clean_text
from search import find_best_match
from loader import load_knowledge

knowledge = load_knowledge()

print("================= FAQ ===================")

for index, item in enumerate(knowledge, start = 1):
    print(f"{index}. {item['question']}")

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
        print("\nBot: Sorry, I don't know the answer.")
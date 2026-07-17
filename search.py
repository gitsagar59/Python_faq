from utils import STOP_WORDS, clean_text

def similarity_score(question1, question2):
    words1 = clean_text(question1).split()
    words2 = clean_text(question2).split()
    score = 0
    for word in words1:
        if word in STOP_WORDS:
            continue
        if word in words2:
            score += 1
    return score

def find_best_match(knowledge, user_question):
    best_score = 0
    best_answer = None
    MIN_SCORE = 0
    for ques in knowledge:
        keyword_text = " ".join(ques["keywords"])
        search_text = ques["question"] + " " + keyword_text  
        score = similarity_score(search_text, user_question)
        if score > best_score:
            best_score = score
            best_answer = ques["answer"]

    if best_score >= MIN_SCORE:
        return best_answer
        
    return None
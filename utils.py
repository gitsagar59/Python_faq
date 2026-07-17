STOP_WORDS = {
    "what",
    "is",
    "the",
    "a",
    "an",
    "in",
    "on",
    "at",
    "for",
    "of",
    "to",
    "and",
    "or",
    "with",
    "about",
    "can",
    "you",
    "me",
    "tell",
    "explain"
}

import string

def clean_text(text):
    text = text.strip().lower()
    for char in string.punctuation:
        text = text.replace(char, " ")
    return text
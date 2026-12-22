import math
import re
from collections import Counter

from nltk.stem import PorterStemmer
from faqs import FAQS

stemmer = PorterStemmer()
SYNONYMS = {"pay": "payment", "time": "long"}
STOP_WORDS = set("a an the is are am do does did can could i my your you we our me to of for on in it and or what how have has will would take".split())


def clean(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    words = [SYNONYMS.get(w, w) for w in words]
    return [stemmer.stem(w) for w in words if w not in STOP_WORDS]


documents = [clean(q) for q, a in FAQS]
doc_freq = Counter(word for doc in documents for word in set(doc))


def vectorize(words):
    counts = Counter(w for w in words if w in doc_freq)
    return {w: n * (math.log((1 + len(documents)) / (1 + doc_freq[w])) + 1) for w, n in counts.items()}


def cosine_similarity(a, b):
    dot = sum(a[w] * b.get(w, 0) for w in a)
    size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return dot / size if size else 0


faq_vectors = [vectorize(doc) for doc in documents]


def get_answer(user_text):
    if user_text.lower().strip() in ["hi", "hello", "hey", "salam", "assalam o alaikum"]:
        return "Hello! Ask me about delivery, payment, returns or orders."
    user_vector = vectorize(clean(user_text))
    scores = [cosine_similarity(user_vector, v) for v in faq_vectors]
    best = scores.index(max(scores))
    if scores[best] < 0.3:
        return "Sorry, I don't understand. Please email support@example.com."
    return FAQS[best][1]


if __name__ == "__main__":
    print("Chatbot ready! Type 'exit' to stop.")
    while True:
        question = input("You: ")
        if question.lower() == "exit":
            break
        print("Bot:", get_answer(question))
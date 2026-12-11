import tkinter as tk
from tkinter import scrolledtext
import nltk
import re
from nltk.tokenize import wordpunct_tokenize
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# College FAQ Questions and Answers
faqs = [
    ("What courses are available?",
     "Our college offers various undergraduate and postgraduate courses."),

    ("How can I apply for admission?",
     "You can apply for admission through the college admission office."),

    ("What are the college working hours?",
     "College working hours are from 9 AM to 4 PM."),

    ("How can I pay the fees?",
     "You can pay your fees through the college office."),

    ("When will exams be conducted?",
     "Exam schedules will be announced by the college."),

    ("Does the college provide transport?",
     "Yes, college bus transportation is available."),

    ("Is there a library?",
     "Yes, our college has a library for students."),

    ("How can I contact the college?",
     "You can contact the college office for assistance."),

    ("Are there placement opportunities?",
     "Yes, the college provides placement training and opportunities."),

    ("Is attendance compulsory?",
     "Yes, students must maintain the required attendance.")
]

stemmer = PorterStemmer()

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    words = wordpunct_tokenize(text)
    words = [stemmer.stem(word) for word in words]
    return " ".join(words)

questions = [faq[0] for faq in faqs]
processed_questions = [preprocess(q) for q in questions]

vectorizer =TfidfVectorizer(stop_words='english')
faq_vectors = vectorizer.fit_transform(processed_questions)

def get_answer(user_question):
    processed = preprocess(user_question)
    user_vector = vectorizer.transform([processed])

    scores = cosine_similarity(user_vector, faq_vectors)
    best_match = scores.argmax()
    confidence = scores[0][best_match]

    if confidence < 0.45:
        return "Sorry, I don't know the answer. Please contact the college office."

    return faqs[best_match][1]

def send_message():
    question = entry.get().strip()

    if not question:
        return

    chat_area.insert(tk.END, "You: " + question + "\n")

    answer = get_answer(question)
    chat_area.insert(tk.END, "Bot: " + answer + "\n\n")

    entry.delete(0, tk.END)
    chat_area.see(tk.END)

# Create Chatbot Window
window = tk.Tk()
window.title("College FAQ Chatbot")
window.geometry("550x500")

heading = tk.Label(
    window,
    text="COLLEGE FAQ CHATBOT",
    font=("Arial", 18, "bold")
)
heading.pack(pady=10)

chat_area = scrolledtext.ScrolledText(
    window, width=60, height=20
)
chat_area.pack(padx=10, pady=10)

entry = tk.Entry(window, width=45, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=10, pady=10)

send_button = tk.Button(
    window, text="Send", command=send_message
)
send_button.pack(side=tk.LEFT)

chat_area.insert(
    tk.END,
    "Bot: Welcome! Ask me anything about our college.\n\n"
)

window.mainloop()
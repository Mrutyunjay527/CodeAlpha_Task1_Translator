import json
import nltk 
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import scrolledtext


with open("faqs.json","r", encoding="utf-8") as file:
    data = json.load(file)

faqs = data["faqs"]


def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words("english"))
    clean_tokens = [
        word for word in tokens
        if word not in stop_words
        and word not in string.punctuation
    ]

    return " ".join(clean_tokens)

# test1 = preprocess("What is the fee structure?")
# test2 = preprocess("How do I apply for a scholarship?")
# test3 = preprocess("Is there a library on campus?")

# print(test1)  
# print(test2)   
# print(test3)   

processed_questions = [preprocess(faq["question"]) for faq in faqs]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed_questions)


def get_best_answer(user_question):
    processed_input = preprocess(user_question)
    input_vector = vectorizer.transform([processed_input])
    similarity_scores = cosine_similarity(input_vector, tfidf_matrix)
    best_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_index]

    if best_score < 0.1:
        return "sorry, I couldn't find an answer to that. Please try rephrasing!"
    
    return faqs[best_index]["answer"]

window = tk.Tk()
window.title("College FAQ Chatbot")
window.geometry("600x600")
window.resizable(False,False)
window.config(bg="#2f2f42")

tk.Label(
    window,
    text="🎓 College FAQ Chatbot",
    font=("Helvetica", 18, "bold"),
    bg="#2f2f42", fg="#cdd6f4"
).pack(pady=10)

chat_area = scrolledtext.ScrolledText(
    window,
    height=22, width=65,
    font=("Helvetica", 10),
    bg="#313244", fg="#cdd6f4",
    state="disabled",
    relief="flat",
    padx=10, pady=10,
    wrap= tk.WORD
)
chat_area.pack(padx=20, pady=5)

chat_area.tag_config("user", foreground="#cba6f7")
chat_area.tag_config("bot", foreground="#a6e3a1")
chat_area.tag_config("info", foreground="#f38ba8")


input_frame = tk.Frame(window, bg="#575774")
input_frame.pack(pady=8, padx=20, fill="x")

input_box = tk.Entry(
    input_frame,
    font=("Helvetica", 11),
    bg="#313244",fg="#cdd6f4",
    insertbackground="white",
    relief="flat",
    width= 48
)
input_box.pack(side="left",padx=(0, 8), ipady=8)

def send_message():
    user_input = input_box.get().strip()
    
    if not user_input:
        return
    
    chat_area.config(state="normal")
    chat_area.insert(tk.END,f"You: {user_input}\n", "user")

    answer = get_best_answer(user_input)

    chat_area.insert(tk.END, f"Bot: {answer}\n\n", "bot")
    chat_area.config(state="disabled")
    chat_area.see(tk.END)

    input_box.delete(0,tk.END)


send_btn = tk.Button(
    input_frame,
    text="Send ➜",
    font=("Helvetica", 11, "bold"),
    bg="#cba6f7", fg="#1e1e2e",
    relief="flat", cursor="hand2",
    command=send_message,
    padx=10, pady=6
)    
send_btn.pack(side="left")


window.bind("<Return>", lambda event: send_message())

chat_area.config(state="normal")
chat_area.insert(tk.END, "Bot: Hello! I am your College FAQ Chatbot.\n", "bot")
chat_area.insert(tk.END, "Bot: Ask me anything about admissions, fees, hostel, library and more!\n\n", "bot")
chat_area.config(state="disabled")

window.mainloop()
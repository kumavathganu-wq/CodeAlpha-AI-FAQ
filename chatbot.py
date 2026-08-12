import customtkinter as ctk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import json
import re
import nltk
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# ---------------- NLTK ----------------
nltk.download("punkt")
nltk.download("stopwords")

# ---------------- Load FAQ ----------------
with open("faq.json", "r", encoding="utf-8") as file:
    faq_data = json.load(file)

questions = [item["question"] for item in faq_data]
answers = [item["answer"] for item in faq_data]

stop_words = set(stopwords.words("english"))

# ---------------- Text Preprocessing ----------------
def preprocess(text):
    text = text.lower()

    replacements = {
        "ai": "artificial intelligence",
        "ml": "machine learning",
        "dl": "deep learning",
        "nlp": "natural language processing",
        "cv": "computer vision"
    }

    for short, full in replacements.items():
        text = re.sub(rf"\b{short}\b", full, text)

    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    tokens = word_tokenize(text)

    tokens = [w for w in tokens if w not in stop_words]

    return " ".join(tokens)

processed_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer(ngram_range=(1, 2))

question_vectors = vectorizer.fit_transform(processed_questions)

# ---------------- Find Best Answer ----------------
def get_answer(question):

    processed = preprocess(question)

    vector = vectorizer.transform([processed])

    similarity = cosine_similarity(vector, question_vectors)

    index = similarity.argmax()

    score = similarity[0][index]

    if score >= 0.18:
        return answers[index], score

    return (
        "Sorry, I couldn't understand your question. Please try asking in a different way.",
        score,
    )
# ---------------- APP ----------------
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("🤖 AI FAQ Chatbot")
app.geometry("900x700")
app.configure(fg_color="#F5F7FA")

dark_mode = False

# ---------------- Header ----------------
header = ctk.CTkFrame(app, height=70, corner_radius=0)
header.pack(fill="x")

title = ctk.CTkLabel(
    header,
    text="🤖 AI FAQ Chatbot",
    font=("Segoe UI", 24, "bold")
)
title.pack(side="left", padx=20, pady=15)

def toggle_theme():
    global dark_mode
    dark_mode = not dark_mode

    if dark_mode:
        ctk.set_appearance_mode("Dark")
        theme_btn.configure(text="☀ Light")
    else:
        ctk.set_appearance_mode("Light")
        theme_btn.configure(text="🌙 Dark")

theme_btn = ctk.CTkButton(
    header,
    text="🌙 Dark",
    width=110,
    command=toggle_theme
)
theme_btn.pack(side="right", padx=20)

# ---------------- Chat Area ----------------
chat_frame = ctk.CTkFrame(app)
chat_frame.pack(fill="both", expand=True, padx=15, pady=15)

chat_area = ScrolledText(
    chat_frame,
    wrap="word",
    font=("Segoe UI", 11),
    bd=0,
    padx=12,
    pady=12
)

chat_area.pack(fill="both", expand=True)

chat_area.insert(
    "end",
    "🤖 Welcome to AI FAQ Chatbot\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "Hello! 👋\n\n"
    "You can ask questions about:\n\n"
    "• Artificial Intelligence\n"
    "• Machine Learning\n"
    "• Python\n"
    "• NLP\n"
    "• TensorFlow\n"
    "• OpenCV\n\n"
)

chat_area.configure(state="disabled")

# ---------------- Bottom ----------------
bottom = ctk.CTkFrame(app)
bottom.pack(fill="x", padx=15, pady=(0, 15))

entry = ctk.CTkEntry(
    bottom,
    placeholder_text="Type your question here...",
    font=("Segoe UI", 13),
    height=45
)

entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

send_btn = ctk.CTkButton(
    bottom,
    text="➤ Send",
    width=110
)

send_btn.pack(side="left", padx=5)

clear_btn = ctk.CTkButton(
    bottom,
    text="🗑 Clear",
    width=100,
    fg_color="red"
)

clear_btn.pack(side="left", padx=5)

# ---------------- Confidence ----------------
confidence_label = ctk.CTkLabel(
    app,
    text="Confidence : 0%"
)

confidence_label.pack(pady=(0,5))

progress = ctk.CTkProgressBar(app)
progress.pack(fill="x", padx=20)

progress.set(0)

# ---------------- Status ----------------
status = ctk.CTkLabel(
    app,
    text="🟢 Ready | FAQ Loaded Successfully"
)

status.pack(pady=10)
# ---------------- SEND MESSAGE ----------------
def send_message(event=None):

    question = entry.get().strip()

    if question == "":
        return

    time = datetime.now().strftime("%H:%M")

    chat_area.configure(state="normal")

    # User Message
    chat_area.insert(
        "end",
        f"\n🧑 You ({time})\n"
        f"────────────────────\n"
        f"{question}\n\n"
    )

    entry.delete(0, "end")

    # Typing Animation
    chat_area.insert("end", "🤖 Bot is typing...\n")
    chat_area.see("end")
    app.update()

    app.after(800)

    chat_area.delete("end-2l", "end-1l")

    answer, score = get_answer(question)

    # Bot Message
    chat_area.insert(
        "end",
        f"🤖 Bot ({time})\n"
        f"────────────────────\n"
        f"{answer}\n\n"
    )

    confidence_label.configure(
        text=f"Confidence : {score*100:.1f}%"
    )

    progress.set(score)

    chat_area.configure(state="disabled")
    chat_area.see("end")


# ---------------- CLEAR CHAT ----------------
def clear_chat():

    if messagebox.askyesno(
        "Clear Chat",
        "Do you want to clear all messages?"
    ):

        chat_area.configure(state="normal")

        chat_area.delete("1.0", "end")

        chat_area.insert(
            "end",
            "🤖 Welcome Back!\n\n"
            "Ask me anything about:\n"
            "• Artificial Intelligence\n"
            "• Machine Learning\n"
            "• Python\n"
            "• NLP\n"
            "• TensorFlow\n"
            "• OpenCV\n\n"
        )

        progress.set(0)

        confidence_label.configure(
            text="Confidence : 0%"
        )

        chat_area.configure(state="disabled")


# ---------------- CONNECT BUTTONS ----------------
send_btn.configure(command=send_message)

clear_btn.configure(command=clear_chat)

entry.bind("<Return>", send_message)

entry.focus()

# ---------------- START APPLICATION ----------------
app.mainloop()

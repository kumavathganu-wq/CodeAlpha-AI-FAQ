# 🤖 AI FAQ Chatbot

## 📌 Project Overview

The AI FAQ Chatbot is a desktop application developed using Python and CustomTkinter. It answers frequently asked questions (FAQs) using Natural Language Processing (NLP). The chatbot compares the user's question with stored FAQs using TF-IDF Vectorization and Cosine Similarity to provide the most relevant answer.

This project demonstrates the use of Python, NLP, GUI development, and Machine Learning techniques in a simple and user-friendly chatbot.

---

## 🎯 Features

- Modern graphical user interface using CustomTkinter
- FAQ data stored in JSON format
- Natural Language Processing (NLTK)
- TF-IDF Vectorization
- Cosine Similarity for question matching
- Confidence score display
- Dark and Light mode toggle
- Typing animation
- Clear Chat option
- Enter key support
- Scrollable chat window
- Easy to add or modify FAQs

---

## 🛠 Technologies Used

- Python 3.x
- CustomTkinter
- Tkinter
- NLTK
- Scikit-learn
- JSON
- Regular Expressions (re)

---

## 📂 Project Structure

```
FAQ_Chatbot/
│── chatbot.py
│── faq.json
│── requirements.txt
│── README.md
```

---

## 📦 Installation

Install the required libraries:

```bash
pip install customtkinter
pip install nltk
pip install scikit-learn
```

Download NLTK resources:

```python
import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
```

---

## ▶️ How to Run

Run the following command:

```bash
python chatbot.py
```

---

## 💬 Sample Questions

- What is AI?
- Explain Artificial Intelligence.
- What is Machine Learning?
- What is NLP?
- What is Python?
- Who developed Python?
- What is TensorFlow?
- What is OpenCV?
- What is Data Science?

---

## ⚙️ How It Works

1. Loads FAQ data from `faq.json`.
2. Preprocesses the text using NLTK.
3. Converts questions into TF-IDF vectors.
4. Calculates Cosine Similarity between the user's query and stored FAQs.
5. Finds the most relevant question.
6. Displays the best answer along with the confidence score.

---

## 🚀 Future Enhancements

- Voice Input
- Text-to-Speech
- Multi-language Support
- Database Integration
- AI Intent Recognition
- Speech Recognition
- Chat History Export

---

## 👨‍💻 Developed By

**Ganapathi Kumavath**

BCA Student

Artificial Intelligence Internship Project
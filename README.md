# College Chatbot (Flask + ML)

A simple College Chatbot web application built using **Flask**, **NLTK**, and **Scikit-learn**.
It uses an `intents.json` file to train a basic text classification model and replies to user messages.

---

## 📌 Features
- Login page (roll number based)
- Chatbot interface
- ML model using Logistic Regression
- Intents-based responses
- Simple session handling (login/logout)

---

## 🛠️ Technologies Used
- Python
- Flask
- NLTK
- Scikit-learn
- JSON (intents)

---

## 📂 Project Files
- `app.py` → Flask web app (routes + session)
- `chatbot.py` → Model training + chatbot response logic
- `intents.json` → Chatbot training patterns and responses

---

## ✅ Setup & Run

### 1️⃣ Install requirements
```bash
pip install flask nltk scikit-learn

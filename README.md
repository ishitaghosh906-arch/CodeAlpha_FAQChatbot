# 🤖 MindMate AI – AI-Powered FAQ Chatbot

MindMate AI is an AI-powered FAQ chatbot developed as part of the CodeAlpha Artificial Intelligence Internship.

It helps users find answers to frequently asked questions related to Artificial Intelligence through an interactive chat interface.

## 🌐 Live Demo

👉 https://codealpha-faqchatbot-6del.onrender.com/

## ✨ Features

- AI and Artificial Intelligence focused FAQ chatbot
- Large collection of predefined FAQ questions and answers
- NLP-based text preprocessing
- Question matching using TF-IDF vectorization
- Cosine similarity for finding relevant answers
- Question variations for better matching
- Interactive chatbot interface
- Chat history management
- New conversation support
- Responsive user interface

## 🛠️ Technologies Used

- Python
- Flask
- NLTK
- Scikit-learn
- HTML5
- CSS3
- JavaScript
- JSON

## 📂 Project Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── chatbot.py
├── faq_data.json
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    └── index.html
```

## 🧠 NLP Processing

The chatbot uses Natural Language Processing techniques:

1. Lowercase conversion
2. Special character removal
3. Word tokenization
4. Stemming using PorterStemmer
5. TF-IDF vectorization
6. Cosine similarity-based FAQ matching

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ishitaghosh906-arch/CodeAlpha_FAQChatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd CodeAlpha_FAQChatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 📚 FAQ Dataset

The chatbot uses `faq_data.json` to store questions, answers, and question variations.

## 🎯 Internship Project

Developed as part of the **CodeAlpha Artificial Intelligence Internship**.

## 👩‍💻 Author

**Ishita Ghosh**

B.Tech – Information Technology

GitHub: https://github.com/ishitaghosh906-arch

## 📄 License

This project is created for educational and internship purposes.

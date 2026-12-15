# 🤖 MindMate AI – AI-Powered FAQ Chatbot

MindMate AI is an AI-powered FAQ chatbot developed as part of the CodeAlpha Artificial Intelligence Internship.

It helps users find answers to frequently asked questions related to Artificial Intelligence through an interactive chat interface.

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

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd CodeAlpha_FAQChatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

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

Developed as part of the CodeAlpha Artificial Intelligence Internship.

## 👩‍💻 Author

Ishita Ghosh

B.Tech – Information Technology

## 📄 License

This project is created for educational and internship purposes.
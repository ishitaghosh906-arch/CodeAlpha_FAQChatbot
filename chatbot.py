
import json
import re
import os
import nltk

from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------------
# 1. Load and Validate FAQ Data
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_FILE = os.path.join(BASE_DIR, "faq_data.json")

try:
    with open(FAQ_FILE, "r", encoding="utf-8") as file:
        faq_data = json.load(file)

except json.JSONDecodeError as error:
    raise ValueError(
        f"Invalid JSON in faq_data.json: {error}"
    )

except FileNotFoundError:
    raise FileNotFoundError(
        "faq_data.json file was not found."
    )


if not isinstance(faq_data, dict) or "faqs" not in faq_data:
    raise ValueError(
        "Invalid FAQ structure. Expected a 'faqs' list."
    )

faqs = faq_data["faqs"]

if not isinstance(faqs, list) or not faqs:
    raise ValueError("FAQ list is empty or invalid.")


for index, faq in enumerate(faqs):

    if not isinstance(faq, dict):
        raise ValueError(f"FAQ {index + 1} must be an object.")

    if not isinstance(faq.get("question"), str) or not faq["question"].strip():
        raise ValueError(f"FAQ {index + 1} has an invalid question.")

    if not isinstance(faq.get("answer"), str) or not faq["answer"].strip():
        raise ValueError(f"FAQ {index + 1} has an invalid answer.")

    if not isinstance(faq.get("variations", []), list):
        raise ValueError(
            f"FAQ {index + 1} has invalid question variations."
        )


# -----------------------------------
# 2. Initialize NLP Tools
# -----------------------------------

stemmer = PorterStemmer()


# -----------------------------------
# 3. Text Preprocessing
# -----------------------------------

def preprocess_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    tokens = nltk.wordpunct_tokenize(text)

    processed_tokens = []

    for token in tokens:

        if token.isalpha() and len(token) > 1:

            token = stemmer.stem(token)

            processed_tokens.append(token)

        elif token.isdigit():

            processed_tokens.append(token)

    return " ".join(processed_tokens)


# -----------------------------------
# 4. Prepare FAQ Questions
# -----------------------------------

all_questions = []
faq_indexes = []

for index, faq in enumerate(faqs):

    variations = [faq["question"]]

    variations.extend(faq.get("variations", []))

    for question in variations:

        if not isinstance(question, str) or not question.strip():
            continue

        processed_question = preprocess_text(question)

        if processed_question:

            all_questions.append(processed_question)

            faq_indexes.append(index)


if not all_questions:
    raise ValueError("No valid FAQ questions found.")


# -----------------------------------
# 5. TF-IDF Vectorization
# -----------------------------------

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    sublinear_tf=True,
    stop_words="english"
)

faq_vectors = vectorizer.fit_transform(all_questions)


# -----------------------------------
# 6. Fallback Response
# -----------------------------------

def fallback_response():

    return {
        "answer": (
            "Sorry, I could not find a relevant answer "
            "in my AI FAQ database. Please try rephrasing "
            "your question or ask something related to "
            "Artificial Intelligence and Machine Learning."
        ),
        "score": 0,
        "matched": False
    }


# -----------------------------------
# 7. Main Chatbot Function
# -----------------------------------

def get_response(user_question):

    if not isinstance(user_question, str) or not user_question.strip():

        return {
            "answer": "Please enter a valid question.",
            "score": 0,
            "matched": False
        }

    processed_input = preprocess_text(user_question)

    if not processed_input:
        return fallback_response()

    print("\nUser Question:", user_question)


    # -----------------------------------
    # TF-IDF Similarity Matching
    # -----------------------------------

    user_vector = vectorizer.transform([processed_input])

    similarities = cosine_similarity(
        user_vector,
        faq_vectors
    )[0]


    # -----------------------------------
    # Find Best FAQ Match
    # -----------------------------------

    faq_scores = {}

    for position, score in enumerate(similarities):

        faq_index = faq_indexes[position]

        if faq_index not in faq_scores:

            faq_scores[faq_index] = float(score)

        else:

            faq_scores[faq_index] = max(
                faq_scores[faq_index],
                float(score)
            )


    best_faq_index = max(
        faq_scores,
        key=faq_scores.get
    )

    best_score = faq_scores[best_faq_index]

    best_faq = faqs[best_faq_index]


    print("Best Match:", best_faq["question"])

    print("Similarity Score:", round(best_score, 3))


    # -----------------------------------
    # Confidence Threshold
    # -----------------------------------

    threshold = 0.35

    if best_score < threshold:

        print("No Relevant FAQ Found")

        return fallback_response()


    # -----------------------------------
    # Return Matched Answer
    # -----------------------------------

    return {
        "answer": best_faq["answer"],
        "score": round(best_score, 2),
        "matched": True
    }

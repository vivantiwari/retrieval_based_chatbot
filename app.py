import string
import nltk
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

app = Flask(__name__)
CORS(app)

faq_questions = [
    "What is the name of the institute?",
    "What courses are offered?",
    "What is the fee structure?",
    "How can I apply for admission?",
    "What is the eligibility criteria?",
    "What are the class timings?",
    "What are the working days?",
    "Where is the institute located?",
    "What is the contact number?",
    "Is hostel facility available?",
    "How are placements at the institute?"
]

faq_answers = [
    "The institute name is ABC Institute of Technology.",
    "We offer B.Tech, M.Tech, MBA, and Diploma courses.",
    "The annual fee ranges from ₹80,000 to ₹1,20,000 depending on the course.",
    "Admissions are based on entrance exams and merit.",
    "Eligibility varies by course. Generally, 10+2 is required for undergraduate programs.",
    "Classes run from 9:00 AM to 4:00 PM.",
    "The institute operates from Monday to Friday.",
    "We are located at Main Road, City Center, New Delhi.",
    "You can contact us at +91-9876543210.",
    "Yes, hostel facilities are available for both boys and girls.",
    "We provide excellent placement support with top companies visiting every year."
]

def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

processed_questions = [preprocess(q) for q in faq_questions]

vectorizer = TfidfVectorizer(ngram_range=(1,2))
tfidf_matrix = vectorizer.fit_transform(processed_questions)

def get_response(user_query):
    user_query = preprocess(user_query)
    user_vector = vectorizer.transform([user_query])
    similarity_scores = cosine_similarity(user_vector, tfidf_matrix)
    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_match_index]

    if best_score < 0.2:
        return "Sorry, I couldn't find a relevant answer."

    return faq_answers[best_match_index]

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_query = data.get("message")
    response = get_response(user_query)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)

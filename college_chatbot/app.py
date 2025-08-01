from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3
from fuzzywuzzy import fuzz

app = Flask(__name__)
CORS(app)  # Enables Cross-Origin Resource Sharing

# Function to find best-matching answer
def find_best_match(user_input):
    user_input = user_input.strip().lower()

    # Custom greetings (manual override)
    greetings = ["hello", "hi", "hey", "helo", "heyy", "hii"]
    if user_input in greetings:
        return "Hello! 👋 How can I assist you today?"

    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute("SELECT question, answer FROM faqs")
    data = cursor.fetchall()
    conn.close()

    # Exact match
    for question, answer in data:
        if user_input == question.strip().lower():
            return answer

    # Fuzzy match
    best_score = 0
    best_answer = None
    for question, answer in data:
        score = fuzz.partial_ratio(user_input, question.lower())
        if score > best_score:
            best_score = score
            best_answer = answer

    return best_answer if best_score >= 60 else "Sorry, I don't know that yet. You can check the website or contact admin."

# Homepage route
@app.route('/')
def homepage():
    return render_template('home.html')

# Chatbot UI route
@app.route('/chat')
def chat_page():
    return render_template('index.html')

# API route for chatbot response
@app.route('/get', methods=['POST'])
def get_bot_response():
    data = request.get_json()
    user_message = data.get('message', '')
    response = find_best_match(user_message)
    return jsonify({'reply': response})

if __name__ == '__main__':
    app.run(debug=True)


from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Chat API
@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Invalid request."
            }), 400

        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "error": "Please enter a question."
            }), 400

        # Get chatbot response
        response = get_response(user_message)

        return jsonify(response)

    except Exception as error:

        print("Error:", error)

        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)

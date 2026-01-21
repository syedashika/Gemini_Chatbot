import os
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__, static_folder="../frontend")

model = genai.GenerativeModel(model_name="gemini-2.5-flash")

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/style.css")
def css():
    return send_from_directory(app.static_folder, "style.css")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"response": "Please enter a message."})
    
    response = model.generate_content(user_message)
    print("User:", user_message)
    print("Bot:", response.text)
    return jsonify({"response": response.text})

@app.route("/favicon.ico")
def favicon():
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)

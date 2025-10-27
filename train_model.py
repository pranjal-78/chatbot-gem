from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
import google.generativeai as genai

# ---------------------------
# Step 1: Load API key
# ---------------------------
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# Configure Gemini API
genai.configure(api_key=API_KEY)

# ---------------------------
# Step 2: Flask app setup
# ---------------------------
app = Flask(__name__)

MODEL_NAME = "gemini-2.5-pro"

def get_gemini_response(prompt):
    """Send user input to Gemini and get back a response"""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ Error: {e}"

# ---------------------------
# Step 3: Routes
# ---------------------------
@app.route("/", methods=["GET", "POST"])
def home():
    bot_response = ""
    user_input = ""

    if request.method == "POST":
        user_input = request.form["message"]
        bot_response = get_gemini_response(user_input)

    return render_template("sike.html", user_input=user_input, bot_response=bot_response)

# ---------------------------
# Step 4: Run Flask app
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)



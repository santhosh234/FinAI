import os
from flask import Flask, request, jsonify, send_from_directory
from google import genai
from dotenv import load_dotenv
from flask_cors import CORS # Needed to allow your frontend to talk to the backend

# Load environment variables (like the API key) from .env file
load_dotenv()

app = Flask(__name__)
# Enable CORS for all routes so your frontend can access it
CORS(app) 

# --- Gemini API Setup ---
API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-2.5-flash"


# --- API Endpoint to Interact with Gemini ---
@app.route('/generate-content', methods=['POST'])
def generate_content():
    try:
        # 1. Get the user's prompt from the frontend's request body
        data = request.get_json()
        user_prompt = data.get('prompt')

        if not user_prompt:
            return jsonify({"error": "No prompt provided"}), 400

        # 2. Call the Gemini API
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_prompt
        )

        # 3. Send the AI's text response back to the frontend
        return jsonify({
            "success": True,
            "ai_response": response.text
        })

    except Exception as e:
        print(f"An error occurred: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

# --- Serve Static Frontend Files (Optional but helpful) ---
@app.route('/')
def serve_index():
    # This serves the index.html from your frontend folder
    return send_from_directory('../frontend', 'index.html')

if __name__ == '__main__':
    # Run the server on a port (e.g., 5000)
    app.run(debug=True, port=5000)
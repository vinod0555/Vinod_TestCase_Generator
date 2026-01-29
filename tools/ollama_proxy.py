import os
import requests
import json
from flask import Flask, request, jsonify
from flask_cors import CORS

# --- Layer 3: Tool Definition ---
# This script acts as the Tool Layer, wrapping the raw Ollama API
# with specific business logic and validation.

app = Flask(__name__)
CORS(app)  # Enable CORS for the frontend

OLLAMA_URL = "http://localhost:11434/api/generate"
# Default Model - can be overridden by env or request
MODEL = "llama3.2"

# --- The Template Store (To be replaced by User Input) ---
SYSTEM_TEMPLATE = """
You are a QA Lead. Convert the user's requirements into a JSON list of test cases.
Each test case must have: id, title, preconditions, steps, expected_result.
Output ONLY raw JSON. No markdown formatting. Do not include 'Here is the json' text.
"""

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"status": "online", "model": MODEL})

@app.route('/generate', methods=['POST'])
def generate_test_cases():
    data = request.json
    user_input = data.get('input', '')
    
    if len(user_input) < 5:
        return jsonify({"error": "Input too short"}), 400

    # Clean the prompt
    full_prompt = f"{SYSTEM_TEMPLATE}\n\nUser Requirement: {user_input}"

    payload = {
        "model": MODEL,
        "prompt": full_prompt,
        "stream": False,
        "format": "json" # Enforce JSON mode if supported by model/ollama version
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        
        result = response.json()
        generated_text = result.get('response', '')
        
        # lightweight validation ensuring it's at least looking like JSON
        try:
            json_output = json.loads(generated_text)
            return jsonify({"success": True, "data": json_output})
        except json.JSONDecodeError:
            # Fallback if model returned text with JSON inside
            return jsonify({"success": True, "data_raw": generated_text, "warning": "Could not parse strict JSON"})

    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Ollama is not running on localhost:11434"}), 503
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Layer 3 Tool Service (Ollama Proxy) Starting on Port 5000...")
    app.run(port=5000, debug=True)

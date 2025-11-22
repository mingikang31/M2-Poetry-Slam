"""
api.py
Mingi Kang

A Flask API to interact with the Interactive Poetry Generation system. Provides endpoints to start a session, generate continuation options, update the poem, and retrieve the current poem state. This allows the frontend or other clients to communicate with the poetry session backend. 
"""
from flask import Flask, request, jsonify 
from flask_cors import CORS

from interactive_poet import InteractivePoet
from poetry_session import PoetrySession
from ngram import NGram
from bag_of_words import BagOfWords
from template import TemplateGenerator
from text_preprocessor import TextPreprocessor
from evaluate import analyze_tone_and_mood
from utils import load_from_pickle

# Initialize Poetry Session
poetrysession = load_from_pickle("Pickle/poetry_session.pkl")

# Initialize Flask app
app = Flask(__name__)

# Allow all CORS requests
CORS(app)

"""Endpoints for APIs"""
@app.route('/api/start_session', methods=['POST'])
def start_session():
    """Start a new session with a starting line"""
    data = request.json or {}
    user_start = data.get('user_start', '')
    poetrysession.api_start_session(user_start)
    return jsonify({
        "status": "Started Poem Generation Session.",
        "current_poem": poetrysession.api_get_poem()
    })

@app.route('/api/generate_options', methods=['POST'])
def generate_options():
    """Generate continuation options based on user input or context"""
    data = request.json or {}
    user_input = data.get('user_input', None) # Optional context
    
    try:
        options = poetrysession.api_generate_options(user_input)
        return jsonify({
            "options": options
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/update_poem', methods=['POST'])
def update_poem():
    """Update poem with selected text"""
    data = request.json or {}
    text = data.get('text', '')
    
    updated_poem = poetrysession.api_update_poem(text)
    return jsonify({
        "current_poem": updated_poem, 
        "analysis": analyze_tone_and_mood(updated_poem)
    })

@app.route('/api/get_poem', methods=['GET'])
def get_poem():
    """Get current poem state"""
    current_poem = poetrysession.api_get_poem() 
    return jsonify({
        "current_poem": current_poem,
        "analysis": analyze_tone_and_mood(current_poem)
    })

@app.route('/api/reset', methods=['GET'])
def reset_poem_session():
    """Endpoint to reset the poetry session"""
    poetrysession.reset_session()
    return jsonify({
        "status": "Poetry session has been reset."
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')
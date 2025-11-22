"""
evaluate.py
Mingi Kang

Evaluate function assesses the tone and mood of the generated poems using TextBlob and NRCLex libraries. 
"""
from textblob import TextBlob
from nrclex import NRCLex


def analyze_tone_and_mood(poem_text):
    """ Analyzes sentiment (tone), specific emotions (mood). """
    blob = TextBlob(poem_text)
    emotion_analyzer = NRCLex(poem_text)
    
    # Tone/Polarity Analysis
    polarity = blob.sentiment.polarity
    tone_label = "Neutral"
    if polarity > 0.1:
        tone_label = "Positive"
    elif polarity < -0.1:
        tone_label = "Negative"

    # Emotion/Mood Analysis
    top_emotions = emotion_analyzer.top_emotions
    if top_emotions: 
        mood_label = top_emotions[0][0]
        mood_score = top_emotions[0][1]
    else:
        mood_label = "Neutral"
        mood_score = 0.0
    
    return {
        "tone": {
            "label": tone_label,
            "score": polarity
        },
        "mood": {
            "label": mood_label,
            "score": mood_score
        }
    }

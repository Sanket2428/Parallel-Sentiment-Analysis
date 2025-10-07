# backend/sentiment_worker.py
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

sia = None

def init_worker():
    global sia
    nltk.download("vader_lexicon")
    sia = SentimentIntensityAnalyzer()

def analyze_text(text):
    global sia
    if not sia:
        init_worker()
    return sia.polarity_scores(text)

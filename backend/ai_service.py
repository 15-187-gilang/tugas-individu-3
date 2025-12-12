import json
import os
from transformers import pipeline

# Initialize Hugging Face sentiment analysis
try:
    sentiment_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
except Exception as e:
    print(f"Warning: Could not load sentiment model: {e}")
    sentiment_pipeline = None

# Try to initialize Gemini API (optional)
try:
    import google.generativeai as genai
    genai.configure(api_key=os.getenv('GEMINI_API_KEY', ''))
except Exception as e:
    print(f"Warning: Gemini API not configured: {e}")
    genai = None

def analyze_sentiment(text):
    """
    Analyze sentiment using Hugging Face pre-trained model
    Returns: {sentiment: 'positive/negative/neutral', score: 0-100}
    """
    try:
        if sentiment_pipeline is None:
            # Fallback to simple keyword-based analysis
            text_lower = text.lower()
            positive_words = ['good', 'great', 'excellent', 'amazing', 'love', 'bagus', 'sangat bagus', 'excellent', 'memuaskan', 'puas']
            negative_words = ['bad', 'terrible', 'awful', 'hate', 'poor', 'buruk', 'jelek', 'mengecewakan', 'kecewa', 'rusak']
            
            pos_count = sum(1 for word in positive_words if word in text_lower)
            neg_count = sum(1 for word in negative_words if word in text_lower)
            
            if pos_count > neg_count:
                return {'sentiment': 'positive', 'score': 75 + (pos_count * 5)}
            elif neg_count > pos_count:
                return {'sentiment': 'negative', 'score': max(0, 25 - (neg_count * 5))}
            else:
                return {'sentiment': 'neutral', 'score': 50}
        
        result = sentiment_pipeline(text[:512])  # limit to 512 tokens
        label = result[0]['label'].lower()
        score = int(result[0]['score'] * 100)
        
        # Map POSITIVE/NEGATIVE to our labels
        if label == 'positive':
            sentiment = 'positive'
        elif label == 'negative':
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
            
        return {
            'sentiment': sentiment,
            'score': score
        }
    except Exception as e:
        print(f"Sentiment analysis error: {e}")
        return {
            'sentiment': 'neutral',
            'score': 50
        }

def extract_key_points(text):
    """
    Extract key points using Gemini API or fallback simple extraction
    Returns: list of key points
    """
    try:
        # Skip Gemini API call entirely - use simple extraction only
        text_lower = text.lower()
        words = text_lower.split()
        
        # Simple extraction: find words after positive/negative indicators
        indicators = ['good', 'bad', 'fast', 'slow', 'quality', 'price', 'design', 
                      'bagus', 'cepat', 'lambat', 'kualitas', 'harga', 'desain',
                      'positive', 'negative', 'excellent', 'poor', 'great', 'terrible']
        
        key_points = []
        for i, word in enumerate(words):
            if word in indicators and i + 1 < len(words):
                # Get the next few words as context
                context = ' '.join(words[i:min(i+3, len(words))])
                if context not in key_points:
                    key_points.append(context)
        
        # If no key points found from indicators, just return main subjects
        if not key_points:
            # Extract common nouns (simple approach: look for capitalized words or long words)
            words_capitalized = [word for word in text.split() if len(word) > 3]
            key_points = words_capitalized[:5]
        
        return key_points[:5] if key_points else ["Product review analyzed"]
    
    except Exception as e:
        print(f"Key extraction error: {e}")
        return ["Unable to extract key points"]


def analyze_review(review_text):
    """
    Complete review analysis
    """
    sentiment_result = analyze_sentiment(review_text)
    key_points = extract_key_points(review_text)
    
    return {
        'sentiment': sentiment_result['sentiment'],
        'sentiment_score': sentiment_result['score'],
        'key_points': key_points
    }


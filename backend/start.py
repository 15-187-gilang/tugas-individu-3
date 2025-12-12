#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Product Review Analyzer - Flask Minimal API
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys

app = Flask(__name__)
CORS(app)

# Global review storage
reviews = []


@app.route('/api/analyze-review', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        text = data.get('review_text', '').strip()
        
        if not text:
            return jsonify({'error': 'Review text required'}), 400
        
        # Simple sentiment analysis
        text_lower = text.lower()
        pos_words = ['good', 'great', 'excellent', 'amazing', 'bagus', 'puas', 'berkualitas', 'memuaskan']
        neg_words = ['bad', 'terrible', 'awful', 'poor', 'buruk', 'jelek', 'kecewa', 'rusak']
        
        pos_count = sum(1 for w in pos_words if w in text_lower)
        neg_count = sum(1 for w in neg_words if w in text_lower)
        
        if pos_count > neg_count:
            sentiment, score = 'positive', min(100, 70 + (pos_count * 5))
        elif neg_count > pos_count:
            sentiment, score = 'negative', max(0, 30 - (neg_count * 5))
        else:
            sentiment, score = 'neutral', 50
        
        # Extract key points
        words = [w.rstrip(',.!?') for w in text.split() if len(w) > 4]
        key_points = words[:5] if words else ['Product review']
        
        # Store review
        review_id = len(reviews) + 1
        reviews.append({
            'id': review_id,
            'product_text': text,
            'sentiment': sentiment,
            'sentiment_score': score,
            'key_points': key_points
        })
        
        return jsonify({
            'id': review_id,
            'sentiment': sentiment,
            'sentiment_score': score,
            'key_points': key_points,
            'message': 'Review analyzed successfully'
        }), 200
    
    except Exception as e:
        return jsonify({'error': 'Server error'}), 500


@app.route('/api/reviews', methods=['GET'])
def get_reviews():
    try:
        return jsonify({
            'reviews': reviews[::-1],
            'total': len(reviews)
        }), 200
    except:
        return jsonify({'error': 'Server error'}), 500


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Product Review Analyzer API")
    print("="*50)
    print("📍 http://127.0.0.1:6543")
    print("   POST /api/analyze-review")
    print("   GET  /api/reviews")
    print("="*50 + "\n")
    
    try:
        # Try with explicit INADDR_ANY binding
        app.run(host='0.0.0.0', port=6543, debug=False, use_reloader=False, threaded=True)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

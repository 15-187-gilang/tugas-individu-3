#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Product Review Analyzer - Simple Flask Backend
"""

import json
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from ai_service import analyze_review

load_dotenv()

app = Flask(__name__)
CORS(app)

# Global state
db_available = False
reviews_memory = []

# Try database
try:
    from models import Review, get_db_session, init_db
    init_db()
    db_available = True
    print("✓ Database OK", file=sys.stderr)
except Exception as e:
    print(f"⚠️ DB Error: {e}", file=sys.stderr)
    print("⚠️ Using in-memory storage", file=sys.stderr)


@app.route('/api/analyze-review', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        text = data.get('review_text', '').strip()
        
        if not text:
            return jsonify({'error': 'Text required'}), 400
        
        analysis = analyze_review(text)
        rid = len(reviews_memory) + 1
        
        reviews_memory.append({
            'id': rid,
            'product_text': text,
            'sentiment': analysis['sentiment'],
            'sentiment_score': analysis['sentiment_score'],
            'key_points': analysis['key_points']
        })
        
        return jsonify({
            'id': rid,
            'sentiment': analysis['sentiment'],
            'sentiment_score': analysis['sentiment_score'],
            'key_points': analysis['key_points'],
            'message': 'Analyzed'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/reviews', methods=['GET'])
def get_reviews():
    try:
        return jsonify({
            'reviews': reviews_memory[::-1],
            'total': len(reviews_memory)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("\n🚀 API Server", file=sys.stderr)
    print("📍 http://localhost:6543", file=sys.stderr)
    print("   POST /api/analyze-review", file=sys.stderr)
    print("   GET  /api/reviews\n", file=sys.stderr)
    
    try:
        # Use threaded mode and explicit bind
        app.run(host='127.0.0.1', port=6543, debug=False, threaded=True)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

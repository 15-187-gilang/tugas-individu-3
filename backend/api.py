#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Simple HTTP Server for Product Review Analyzer
"""

import json
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from ai_service import analyze_review
from dotenv import load_dotenv

load_dotenv()

# Global state
reviews_memory = []

# Initialize database
try:
    from models import Review, get_db_session, init_db
    from dotenv import load_dotenv
    
    load_dotenv()
    init_db()
    db_available = True
    print(f"✓ Database connected", file=sys.stderr)
except Exception as e:
    db_available = False
    print(f"⚠️ DB Error: {e}", file=sys.stderr)
    print(f"⚠️ Using in-memory storage", file=sys.stderr)


class APIHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/analyze-review':
            try:
                content_len = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_len).decode('utf-8')
                data = json.loads(body)
                
                text = data.get('review_text', '').strip()
                if not text:
                    self.send_response(400)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(b'{"error":"Text required"}')
                    return
                
                analysis = analyze_review(text)
                rid = 0
                
                # Try to save to database
                if db_available:
                    try:
                        session, engine = get_db_session()
                        review = Review(
                            product_text=text,
                            sentiment=analysis['sentiment'],
                            sentiment_score=analysis['sentiment_score'],
                            key_points=json.dumps(analysis['key_points'])
                        )
                        session.add(review)
                        session.commit()
                        rid = review.id
                        session.close()
                        engine.dispose()
                    except Exception as db_err:
                        print(f"DB save error: {db_err}", file=sys.stderr)
                        # Fallback to memory
                        rid = len(reviews_memory) + 1
                        reviews_memory.append({
                            'id': rid,
                            'product_text': text,
                            'sentiment': analysis['sentiment'],
                            'sentiment_score': analysis['sentiment_score'],
                            'key_points': analysis['key_points']
                        })
                else:
                    # Use memory storage
                    rid = len(reviews_memory) + 1
                    reviews_memory.append({
                        'id': rid,
                        'product_text': text,
                        'sentiment': analysis['sentiment'],
                        'sentiment_score': analysis['sentiment_score'],
                        'key_points': analysis['key_points']
                    })
                
                resp = {
                    'id': rid,
                    'sentiment': analysis['sentiment'],
                    'sentiment_score': analysis['sentiment_score'],
                    'key_points': analysis['key_points']
                }
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(resp).encode('utf-8'))
            
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_GET(self):
        if self.path == '/api/reviews':
            try:
                reviews = []
                
                # Try database first
                if db_available:
                    try:
                        session, engine = get_db_session()
                        db_reviews = session.query(Review).order_by(Review.created_at.desc()).all()
                        for rev in db_reviews:
                            reviews.append({
                                'id': rev.id,
                                'product_text': rev.product_text,
                                'sentiment': rev.sentiment,
                                'sentiment_score': rev.sentiment_score,
                                'key_points': json.loads(rev.key_points) if isinstance(rev.key_points, str) else rev.key_points
                            })
                        session.close()
                        engine.dispose()
                    except Exception as db_err:
                        print(f"DB fetch error: {db_err}", file=sys.stderr)
                        reviews = reviews_memory[::-1]
                else:
                    # Use memory storage
                    reviews = reviews_memory[::-1]
                
                resp = {'reviews': reviews, 'total': len(reviews)}
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(resp).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        pass  # Suppress logging


if __name__ == '__main__':
    print("\n🚀 Product Review Analyzer API", file=sys.stderr)
    print("📍 http://127.0.0.1:6543", file=sys.stderr)
    print("   POST /api/analyze-review", file=sys.stderr)
    print("   GET  /api/reviews\n", file=sys.stderr)
    
    try:
        server = HTTPServer(('127.0.0.1', 6543), APIHandler)
        print("✓ Server started", file=sys.stderr)
        server.serve_forever()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

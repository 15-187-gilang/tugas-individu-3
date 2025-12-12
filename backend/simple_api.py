#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Simple HTTP Server for Product Review Analyzer
No external AI libraries - pure Python analysis
"""

import json
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

# Global review storage
reviews_memory = []


class APIHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/analyze-review':
            try:
                content_len = int(self.headers.get('Content-Length', 0))
                if content_len == 0:
                    self.send_error(400, "Empty request")
                    return
                
                body = self.rfile.read(content_len).decode('utf-8')
                data = json.loads(body)
                
                text = data.get('review_text', '').strip()
                if not text:
                    self.send_error(400, "Review text required")
                    return
                
                # Simple sentiment analysis
                text_lower = text.lower()
                positive_words = ['good', 'great', 'excellent', 'amazing', 'love', 'bagus', 'puas', 'memuaskan', 'berkualitas']
                negative_words = ['bad', 'terrible', 'awful', 'poor', 'hate', 'buruk', 'jelek', 'kecewa', 'rusak']
                
                pos_count = sum(1 for w in positive_words if w in text_lower)
                neg_count = sum(1 for w in negative_words if w in text_lower)
                
                if pos_count > neg_count:
                    sentiment, score = 'positive', min(100, 70 + (pos_count * 5))
                elif neg_count > pos_count:
                    sentiment, score = 'negative', max(0, 30 - (neg_count * 5))
                else:
                    sentiment, score = 'neutral', 50
                
                # Extract key points (first 5 words with length > 4)
                words = [w.rstrip(',.!?') for w in text.split() if len(w) > 4]
                key_points = words[:5] if words else ['Product review']
                
                # Store in memory
                review_id = len(reviews_memory) + 1
                reviews_memory.append({
                    'id': review_id,
                    'product_text': text,
                    'sentiment': sentiment,
                    'sentiment_score': score,
                    'key_points': key_points
                })
                
                response = {
                    'id': review_id,
                    'sentiment': sentiment,
                    'sentiment_score': score,
                    'key_points': key_points,
                    'message': 'Review analyzed successfully'
                }
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode('utf-8'))
            
            except json.JSONDecodeError:
                self.send_error(400, "Invalid JSON")
            except Exception as e:
                self.send_error(500, f"Server error")
        else:
            self.send_error(404, "Not found")
    
    def do_GET(self):
        if self.path == '/api/reviews':
            try:
                response = {
                    'reviews': reviews_memory[::-1],  # Latest first
                    'total': len(reviews_memory)
                }
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode('utf-8'))
            
            except Exception as e:
                self.send_error(500, "Server error")
        else:
            self.send_error(404, "Not found")
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        pass  # Suppress logging


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Product Review Analyzer API")
    print("="*50)
    print("📍 http://127.0.0.1:6543")
    print("   POST /api/analyze-review - Analyze a review")
    print("   GET  /api/reviews - Get all reviews")
    print("="*50 + "\n")
    
    try:
        server = HTTPServer(('127.0.0.1', 6543), APIHandler)
        print("✓ Server started successfully")
        print("Press Ctrl+C to stop\n")
        server.serve_forever()
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

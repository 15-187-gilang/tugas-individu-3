#!/usr/bin/env python
"""
Product Review Analyzer Backend API
Simple implementation with fallback support
"""

import json
import os
import sys
from dotenv import load_dotenv

load_dotenv()

# Import Pyramid components
from pyramid.config import Configurator
from pyramid.view import view_config
from pyramid.response import Response
from waitress import serve

# Import AI service
from ai_service import analyze_review

# Global database availability flag and memory storage
db_available = False
reviews_memory = []

# Try to setup database
try:
    from models import Review, get_db_session, init_db
    init_db()
    db_available = True
    print("✓ Database connection successful")
except Exception as e:
    print(f"⚠️  Database not available: {e}")
    print("⚠️  Using in-memory storage instead")
    db_available = False


class ReviewAPI:
    """API endpoints for review analysis"""
    
    def __init__(self, request):
        self.request = request
    
    @view_config(route_name='analyze_review', request_method='POST', renderer='json')
    def analyze_review_endpoint(self):
        """POST /api/analyze-review - Analyze a product review"""
        try:
            data = self.request.json_body
            review_text = data.get('review_text', '').strip()
            
            if not review_text:
                self.request.response.status = 400
                return {'error': 'Review text is required'}
            
            # Perform analysis
            analysis = analyze_review(review_text)
            
            # Save review
            review_id = 0
            if db_available:
                try:
                    session, engine = get_db_session()
                    review = Review(
                        product_text=review_text,
                        sentiment=analysis['sentiment'],
                        sentiment_score=analysis['sentiment_score'],
                        key_points=json.dumps(analysis['key_points'])
                    )
                    session.add(review)
                    session.commit()
                    review_id = review.id
                    session.close()
                    engine.dispose()
                except Exception as db_error:
                    print(f"DB error: {db_error}")
                    review_id = len(reviews_memory) + 1
                    reviews_memory.append({
                        'id': review_id,
                        'product_text': review_text,
                        'sentiment': analysis['sentiment'],
                        'sentiment_score': analysis['sentiment_score'],
                        'key_points': analysis['key_points']
                    })
            else:
                review_id = len(reviews_memory) + 1
                reviews_memory.append({
                    'id': review_id,
                    'product_text': review_text,
                    'sentiment': analysis['sentiment'],
                    'sentiment_score': analysis['sentiment_score'],
                    'key_points': analysis['key_points']
                })
            
            return {
                'id': review_id,
                'sentiment': analysis['sentiment'],
                'sentiment_score': analysis['sentiment_score'],
                'key_points': analysis['key_points'],
                'message': 'Review analyzed successfully'
            }
        
        except json.JSONDecodeError:
            self.request.response.status = 400
            return {'error': 'Invalid JSON'}
        except Exception as e:
            self.request.response.status = 500
            return {'error': str(e)}
    
    @view_config(route_name='get_reviews', request_method='GET', renderer='json')
    def get_reviews_endpoint(self):
        """GET /api/reviews - Get all reviews"""
        try:
            reviews = []
            
            if db_available:
                try:
                    session, engine = get_db_session()
                    db_reviews = session.query(Review).order_by(Review.created_at.desc()).all()
                    for review in db_reviews:
                        reviews.append({
                            'id': review.id,
                            'product_text': review.product_text,
                            'sentiment': review.sentiment,
                            'sentiment_score': review.sentiment_score,
                            'key_points': json.loads(review.key_points) if isinstance(review.key_points, str) else review.key_points,
                            'created_at': review.created_at.isoformat() if hasattr(review, 'created_at') else ''
                        })
                    session.close()
                    engine.dispose()
                except Exception as db_error:
                    print(f"DB fetch error: {db_error}")
                    reviews = reviews_memory[::-1]
            else:
                reviews = reviews_memory[::-1]
            
            return {'reviews': reviews, 'total': len(reviews)}
        
        except Exception as e:
            self.request.response.status = 500
            return {'error': str(e)}


def main(global_config=None, **settings):
    """Pyramid application factory"""
    config = Configurator()
    
    # Add routes
    config.add_route('analyze_review', '/api/analyze-review')
    config.add_route('get_reviews', '/api/reviews')
    
    # Add CORS headers
    def add_cors_headers(event):
        response = event.response
        response.headers.update({
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST, GET, OPTIONS, DELETE, PUT',
            'Access-Control-Allow-Headers': 'Content-Type, Authorization',
        })
    
    config.add_subscriber(add_cors_headers, 'pyramid.events.NewResponse')
    
    # Register views explicitly
    config.add_view(
        ReviewAPI.analyze_review_endpoint,
        route_name='analyze_review',
        request_method='POST',
        renderer='json'
    )
    config.add_view(
        ReviewAPI.get_reviews_endpoint,
        route_name='get_reviews',
        request_method='GET',
        renderer='json'
    )
    
    return config.make_wsgi_app()


if __name__ == '__main__':
    print("🚀 Starting Product Review Analyzer API...")
    print("📍 Server: http://localhost:6543")
    print("📊 API Endpoints:")
    print("   POST /api/analyze-review - Analyze a review")
    print("   GET  /api/reviews - Get all reviews")
    print()
    
    try:
        app = main()
        serve(app, host='0.0.0.0', port=6543, _quiet=False)
    except Exception as e:
        print(f"❌ Server error: {e}", file=sys.stderr)
        sys.exit(1)

#!/usr/bin/env python
"""
Product Review Analyzer Backend API
Simplified implementation with in-memory fallback
"""

import json
import sys
from dotenv import load_dotenv
from pyramid.config import Configurator
from pyramid.response import Response
from waitress import serve
from ai_service import analyze_review

load_dotenv()

# Global state
db_available = False
reviews_memory = []

# Try database initialization
try:
    from models import Review, get_db_session, init_db
    init_db()
    db_available = True
    print("✓ Database connected")
except Exception as e:
    print(f"⚠️ Database error: {e}")
    print("⚠️ Using in-memory storage")


# View functions
def analyze_review_view(request):
    """POST /api/analyze-review"""
    try:
        data = request.json_body
        review_text = data.get('review_text', '').strip()
        
        if not review_text:
            request.response.status = 400
            return {'error': 'Review text required'}
        
        analysis = analyze_review(review_text)
        review_id = 1
        
        # Try database first
        if db_available:
            try:
                session, engine = get_db_session()
                review_obj = Review(
                    product_text=review_text,
                    sentiment=analysis['sentiment'],
                    sentiment_score=analysis['sentiment_score'],
                    key_points=json.dumps(analysis['key_points'])
                )
                session.add(review_obj)
                session.commit()
                review_id = review_obj.id
                session.close()
                engine.dispose()
            except Exception as db_err:
                # Fallback to memory
                review_id = len(reviews_memory) + 1
                reviews_memory.append({
                    'id': review_id,
                    'product_text': review_text,
                    'sentiment': analysis['sentiment'],
                    'sentiment_score': analysis['sentiment_score'],
                    'key_points': analysis['key_points']
                })
        else:
            # Use memory storage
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
            'message': 'Review analyzed'
        }
    
    except Exception as e:
        request.response.status = 500
        return {'error': str(e)}


def get_reviews_view(request):
    """GET /api/reviews"""
    try:
        reviews = []
        
        if db_available:
            try:
                session, engine = get_db_session()
                db_reviews = session.query(Review).all()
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
            except:
                reviews = reviews_memory[::-1]
        else:
            reviews = reviews_memory[::-1]
        
        return {'reviews': reviews, 'total': len(reviews)}
    
    except Exception as e:
        request.response.status = 500
        return {'error': str(e)}


def cors_header(event):
    """Add CORS headers"""
    event.response.headers.update({
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type',
    })


def main():
    """Create Pyramid app"""
    config = Configurator()
    
    # Routes
    config.add_route('analyze', '/api/analyze-review')
    config.add_route('reviews', '/api/reviews')
    
    # Views
    config.add_view(analyze_review_view, route_name='analyze', request_method='POST', renderer='json')
    config.add_view(get_reviews_view, route_name='reviews', request_method='GET', renderer='json')
    
    # CORS
    config.add_subscriber(cors_header, 'pyramid.events.NewResponse')
    
    return config.make_wsgi_app()


if __name__ == '__main__':
    print("\n🚀 Product Review Analyzer API")
    print("📍 http://localhost:6543")
    print("   POST /api/analyze-review")
    print("   GET  /api/reviews\n")
    
    try:
        app = main()
        serve(app, host='0.0.0.0', port=6543)
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

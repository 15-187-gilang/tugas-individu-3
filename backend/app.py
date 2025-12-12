from pyramid.config import Configurator
from pyramid.view import view_config
from pyramid.response import Response
from pyramid.request import Request
import json
import os
from dotenv import load_dotenv
from ai_service import analyze_review

load_dotenv()

# Try to initialize database, but continue if it fails
try:
    from models import Review, get_db_session, init_db
    init_db()
    db_available = True
except Exception as e:
    print(f"⚠️  Database not available: {e}")
    print("⚠️  Using in-memory storage instead")
    db_available = False
    # In-memory storage fallback
    reviews_memory = []

class ReviewAPI:
    def __init__(self, request):
        self.request = request
        
    @view_config(route_name='analyze_review', request_method='POST', renderer='json')
    def analyze_review_endpoint(self):
        """POST /api/analyze-review - Analyze new review"""
        try:
            data = self.request.json_body
            review_text = data.get('review_text', '').strip()
            
            if not review_text:
                self.request.response.status = 400
                return {'error': 'Review text is required'}
            
            # Analyze review
            analysis = analyze_review(review_text)
            
            # Save to database or memory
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
                    print(f"Database save error: {db_error}")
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
                # Use in-memory storage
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
                'message': 'Review analyzed and saved successfully'
            }
            
        except json.JSONDecodeError:
            self.request.response.status = 400
            return {'error': 'Invalid JSON format'}
        except Exception as e:
            self.request.response.status = 500
            return {'error': f'Server error: {str(e)}'}
    
    @view_config(route_name='get_reviews', request_method='GET', renderer='json')
    def get_reviews_endpoint(self):
        """GET /api/reviews - Get all reviews"""
        try:
            result = []
            
            if db_available:
                try:
                    session, engine = get_db_session()
                    reviews = session.query(Review).order_by(Review.created_at.desc()).all()
                    
                    for review in reviews:
                        review_dict = review.to_dict()
                        # Parse key_points JSON
                        try:
                            review_dict['key_points'] = json.loads(review_dict['key_points'])
                        except:
                            review_dict['key_points'] = []
                        result.append(review_dict)
                    
                    session.close()
                    engine.dispose()
                except Exception as db_error:
                    print(f"Database fetch error: {db_error}")
                    # Fall back to memory storage
                    result = reviews_memory[::-1]  # reverse to get newest first
            else:
                # Use in-memory storage
                result = reviews_memory[::-1]  # reverse to get newest first
            
            return {'reviews': result, 'total': len(result)}
            
        except Exception as e:
            self.request.response.status = 500
            return {'error': f'Server error: {str(e)}'}

def cors_options_view(request):
    """Handle CORS preflight requests"""
    response = Response()
    response.headers.update({
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'POST, GET, OPTIONS, DELETE, PUT',
        'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    })
    return response

def main(global_config, **settings):
    config = Configurator(settings=settings)
    
    # Add CORS
    config.add_route_predicate('cors_enabled', cors_options_view)
    
    # Add routes
    config.add_route('analyze_review', '/api/analyze-review')
    config.add_route('get_reviews', '/api/reviews')
    
    # Add CORS headers to all responses
    def add_cors_headers(event):
        response = event.response
        response.headers.update({
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST, GET, OPTIONS, DELETE, PUT',
            'Access-Control-Allow-Headers': 'Content-Type, Authorization',
        })
    
    config.add_subscriber(add_cors_headers, 'pyramid.events.NewResponse')
    
    # Scan for view config
    config.scan()
    
    return config.make_wsgi_app()

if __name__ == '__main__':
    from waitress import serve
    if __name__ == '__main__':
        app = main({})
        print("🚀 Server running on http://localhost:6543")
        serve(app, host='0.0.0.0', port=6543)

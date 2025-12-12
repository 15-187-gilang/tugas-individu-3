import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './index.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:6543';

function App() {
  const [reviewText, setReviewText] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [reviews, setReviews] = useState([]);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  // Fetch all reviews on component mount
  useEffect(() => {
    fetchReviews();
  }, []);

  const fetchReviews = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/reviews`);
      setReviews(response.data.reviews || []);
    } catch (err) {
      console.error('Error fetching reviews:', err);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!reviewText.trim()) {
      setError('Please enter a review');
      setTimeout(() => setError(''), 3000);
      return;
    }

    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const response = await axios.post(
        `${API_URL}/api/analyze-review`,
        { review_text: reviewText },
        { headers: { 'Content-Type': 'application/json' } }
      );

      setResult(response.data);
      setSuccess('Review analyzed successfully!');
      setReviewText('');
      
      // Refresh reviews list
      setTimeout(() => {
        fetchReviews();
      }, 1000);
    } catch (err) {
      const errorMsg = err.response?.data?.error || 'Failed to analyze review. Please try again.';
      setError(errorMsg);
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    try {
      const date = new Date(dateString);
      return date.toLocaleDateString('id-ID', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    } catch {
      return dateString;
    }
  };

  return (
    <div className="container">
      <header>
        <h1>🔍 Product Review Analyzer</h1>
        <p>Analyze sentiments and extract key insights from customer reviews</p>
      </header>

      <div className="content">
        {/* Input Form */}
        <div className="card">
          <h2>Submit Review</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="review">Product Review</label>
              <textarea
                id="review"
                placeholder="Enter the product review text here..."
                value={reviewText}
                onChange={(e) => setReviewText(e.target.value)}
                disabled={loading}
              />
            </div>

            <button type="submit" disabled={loading}>
              {loading && <span className="loading"></span>}
              {loading ? 'Analyzing...' : 'Analyze Review'}
            </button>

            {error && <div className="error">{error}</div>}
            {success && <div className="success">{success}</div>}

            {/* Result Display */}
            {result && (
              <div className="result">
                <h3>Analysis Result</h3>
                
                <div className="sentiment-badge" style={{
                  backgroundColor: result.sentiment === 'positive' ? '#d4edda' : 
                                  result.sentiment === 'negative' ? '#f8d7da' : '#e7e7e7',
                  color: result.sentiment === 'positive' ? '#155724' : 
                         result.sentiment === 'negative' ? '#721c24' : '#666'
                }}>
                  Sentiment: {result.sentiment.toUpperCase()}
                </div>

                <div>
                  <strong>Confidence Score:</strong>
                  <div className="score-bar">
                    <div className="score-fill" style={{ width: `${result.sentiment_score}%` }}>
                      {result.sentiment_score}%
                    </div>
                  </div>
                </div>

                {result.key_points && result.key_points.length > 0 && (
                  <div className="key-points">
                    <h4>Key Points:</h4>
                    <ul>
                      {result.key_points.map((point, index) => (
                        <li key={index}>{point}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            )}
          </form>
        </div>

        {/* Reviews List */}
        <div className="card">
          <div className="reviews-list">
            <h2>Recent Reviews ({reviews.length})</h2>
            
            {reviews.length === 0 ? (
              <p style={{ color: '#999', textAlign: 'center', padding: '40px 0' }}>
                No reviews yet. Start by analyzing your first review!
              </p>
            ) : (
              reviews.map((review) => (
                <div key={review.id} className="review-item">
                  <div style={{ marginBottom: '10px' }}>
                    <span className="sentiment-badge" style={{
                      backgroundColor: review.sentiment === 'positive' ? '#d4edda' : 
                                      review.sentiment === 'negative' ? '#f8d7da' : '#e7e7e7',
                      color: review.sentiment === 'positive' ? '#155724' : 
                             review.sentiment === 'negative' ? '#721c24' : '#666'
                    }}>
                      {review.sentiment.toUpperCase()}
                    </span>
                    {review.sentiment_score && (
                      <span style={{ marginLeft: '10px', color: '#666' }}>
                        ({review.sentiment_score}%)
                      </span>
                    )}
                  </div>

                  <p><strong>Review:</strong> {review.product_text}</p>

                  {review.key_points && review.key_points.length > 0 && (
                    <p>
                      <strong>Key Points:</strong> {review.key_points.join(', ')}
                    </p>
                  )}

                  <div className="timestamp">
                    {formatDate(review.created_at)}
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;

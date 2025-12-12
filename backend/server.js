// Simple Express Server untuk Product Review Analyzer
const express = require('express');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

// In-memory storage
const reviews = [];

// Simple sentiment analysis
function analyzeSentiment(text) {
  const lower = text.toLowerCase();
  const posWords = ['good', 'great', 'excellent', 'amazing', 'bagus', 'puas', 'berkualitas', 'memuaskan'];
  const negWords = ['bad', 'terrible', 'awful', 'poor', 'buruk', 'jelek', 'kecewa', 'rusak'];
  
  const posCount = posWords.filter(w => lower.includes(w)).length;
  const negCount = negWords.filter(w => lower.includes(w)).length;
  
  let sentiment = 'neutral';
  let score = 50;
  
  if (posCount > negCount) {
    sentiment = 'positive';
    score = Math.min(100, 70 + (posCount * 5));
  } else if (negCount > posCount) {
    sentiment = 'negative';
    score = Math.max(0, 30 - (negCount * 5));
  }
  
  return { sentiment, score };
}

// POST /api/analyze-review
app.post('/api/analyze-review', (req, res) => {
  try {
    const { review_text } = req.body;
    
    if (!review_text || !review_text.trim()) {
      return res.status(400).json({ error: 'Review text required' });
    }
    
    const analysis = analyzeSentiment(review_text);
    
    // Extract key points (words > 4 chars)
    const words = review_text.split(/\s+/).filter(w => w.length > 4).slice(0, 5);
    const key_points = words.length > 0 ? words : ['Product review'];
    
    // Store review
    const id = reviews.length + 1;
    reviews.push({
      id,
      product_text: review_text,
      sentiment: analysis.sentiment,
      sentiment_score: analysis.score,
      key_points
    });
    
    res.json({
      id,
      sentiment: analysis.sentiment,
      sentiment_score: analysis.score,
      key_points,
      message: 'Review analyzed successfully'
    });
  } catch (error) {
    res.status(500).json({ error: 'Server error' });
  }
});

// GET /api/reviews
app.get('/api/reviews', (req, res) => {
  try {
    res.json({
      reviews: reviews.slice().reverse(),
      total: reviews.length
    });
  } catch (error) {
    res.status(500).json({ error: 'Server error' });
  }
});

const PORT = 6543;
app.listen(PORT, () => {
  console.log('\n' + '='.repeat(50));
  console.log('🚀 Product Review Analyzer API');
  console.log('='.repeat(50));
  console.log(`📍 http://localhost:${PORT}`);
  console.log('   POST /api/analyze-review');
  console.log('   GET  /api/reviews');
  console.log('='.repeat(50) + '\n');
});

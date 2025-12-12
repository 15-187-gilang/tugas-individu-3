-- Setup PostgreSQL untuk Product Review Analyzer

-- Create database
CREATE DATABASE product_review_db;

-- Connect to database
\c product_review_db

-- Create Reviews table
CREATE TABLE reviews (
    id SERIAL PRIMARY KEY,
    product_text TEXT NOT NULL,
    sentiment VARCHAR(50),
    sentiment_score INTEGER,
    key_points TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index untuk faster queries
CREATE INDEX idx_sentiment ON reviews(sentiment);
CREATE INDEX idx_created_at ON reviews(created_at DESC);

-- Grant permissions (optional, if using non-postgres user)
GRANT ALL PRIVILEGES ON DATABASE product_review_db TO postgres;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO postgres;

\dt

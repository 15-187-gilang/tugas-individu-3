#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Setup PostgreSQL database untuk Product Review Analyzer
"""

import psycopg2
from psycopg2 import Error
import sys
import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv('DB_HOST', '127.0.0.1')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'product_review_db')

print("\n🔧 Database Setup")
print(f"📍 Host: {DB_HOST}:{DB_PORT}")
print(f"📍 Database: {DB_NAME}")
print(f"📍 User: {DB_USER}\n")

try:
    # Connect to default postgres database
    print("📍 Connecting to PostgreSQL...", file=sys.stderr)
    
    # Try connection dengan password env var
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD if DB_PASSWORD else None,
            dbname='postgres'
        )
    except psycopg2.OperationalError as e:
        # If password auth fails, try without password
        print(f"⚠️  First attempt failed: {str(e)[:50]}...", file=sys.stderr)
        print("🔄 Trying without password...", file=sys.stderr)
        
        # Try connecting without password
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            dbname='postgres'
        )
    conn.autocommit = True
    cur = conn.cursor()
    
    # Check if database exists
    cur.execute("""
        SELECT 1 FROM pg_database 
        WHERE datname = %s
    """, (DB_NAME,))
    
    if not cur.fetchone():
        print(f"📝 Creating database '{DB_NAME}'...", file=sys.stderr)
        cur.execute(f"CREATE DATABASE {DB_NAME}")
        print("✓ Database created", file=sys.stderr)
    else:
        print(f"✓ Database '{DB_NAME}' already exists", file=sys.stderr)
    
    cur.close()
    conn.close()
    
    # Connect to product_review_db
    print(f"📍 Connecting to {DB_NAME}...", file=sys.stderr)
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        dbname=DB_NAME
    )
    cur = conn.cursor()
    
    # Create tables
    print("📝 Creating tables...", file=sys.stderr)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id SERIAL PRIMARY KEY,
            product_text TEXT NOT NULL,
            sentiment VARCHAR(50),
            sentiment_score INTEGER,
            key_points TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create indexes
    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_sentiment 
        ON reviews(sentiment)
    """)
    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_created_at 
        ON reviews(created_at DESC)
    """)
    
    conn.commit()
    print("✓ Tables created", file=sys.stderr)
    
    cur.close()
    conn.close()
    
    print("\n✅ PostgreSQL setup complete!", file=sys.stderr)
    print("Ready to use!", file=sys.stderr)
    
except Error as e:
    print(f"\n❌ PostgreSQL error: {e}", file=sys.stderr)
    sys.exit(1)
except Exception as e:
    print(f"\n❌ Error: {e}", file=sys.stderr)
    sys.exit(1)


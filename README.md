# Product Review Analyzer

Aplikasi untuk menganalisis review produk menggunakan sentiment analysis (Hugging Face) dan ekstraksi key points (Gemini AI).

## 🎯 Fitur

1. **Sentiment Analysis** - Menganalisis sentimen review (positif/negatif/netral) menggunakan Hugging Face
2. **Key Points Extraction** - Ekstraksi poin-poin penting dari review menggunakan Gemini API
3. **Database Integration** - Menyimpan hasil analisis ke PostgreSQL dengan SQLAlchemy ORM
4. **React Frontend** - Antarmuka pengguna yang responsif dan user-friendly
5. **REST API** - Backend API dengan 2 endpoints utama

## 🛠️ Tech Stack

- **Backend**: Python Pyramid Framework
- **Frontend**: React 18
- **Database**: PostgreSQL + SQLAlchemy ORM
- **AI Services**: 
  - Sentiment Analysis: Hugging Face (distilbert-base-uncased-finetuned-sst-2-english)
  - Key Points: Google Gemini API

## 📋 Requirements

### Backend Setup

1. **Buat Python Virtual Environment**
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup Database**
   ```bash
   # Install PostgreSQL jika belum ada
   # Buat database baru: product_review_db
   ```

4. **Konfigurasi Environment**
   - Copy `.env.example` menjadi `.env`
   - Isi konfigurasi:
     ```
     DATABASE_URL=postgresql://username:password@localhost:5432/product_review_db
     GEMINI_API_KEY=your_gemini_api_key
     HUGGING_FACE_API_KEY=your_hugging_face_api_key
     ```
   
   - Dapatkan API Key:
     - **Gemini**: https://ai.google.dev/
     - **Hugging Face**: https://huggingface.co/settings/tokens

5. **Run Backend**
   ```bash
   python app.py
   ```
   Server akan berjalan di `http://localhost:6543`

### Frontend Setup

1. **Install Dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Run Frontend**
   ```bash
   npm start
   ```
   Frontend akan berjalan di `http://localhost:3000`

## 📡 API Endpoints

### 1. Analyze Review
- **URL**: `POST /api/analyze-review`
- **Description**: Menganalisis sentimen dan ekstraksi key points dari review
- **Request Body**:
  ```json
  {
    "review_text": "Produk ini sangat bagus dan kualitasnya memuaskan!"
  }
  ```
- **Response** (200 OK):
  ```json
  {
    "id": 1,
    "sentiment": "positive",
    "sentiment_score": 95,
    "key_points": ["produk bagus", "kualitas memuaskan"],
    "message": "Review analyzed and saved successfully"
  }
  ```

### 2. Get All Reviews
- **URL**: `GET /api/reviews`
- **Description**: Mengambil semua review yang telah dianalisis
- **Response** (200 OK):
  ```json
  {
    "reviews": [
      {
        "id": 1,
        "product_text": "Produk ini sangat bagus...",
        "sentiment": "positive",
        "sentiment_score": 95,
        "key_points": ["produk bagus", "kualitas memuaskan"],
        "created_at": "2024-12-12T10:30:00"
      }
    ],
    "total": 1
  }
  ```

## 🧪 Testing dengan Postman

### Setup Postman Collection

1. **Import Collection**
   - Buka Postman
   - Klik `File` → `Import`
   - Pilih file `postman_collection.json` dari folder project
   - Atau setup manual dengan endpoint berikut

2. **Test POST /api/analyze-review**
   - Method: `POST`
   - URL: `http://localhost:6543/api/analyze-review`
   - Headers: `Content-Type: application/json`
   - Body (raw JSON):
     ```json
     {
       "review_text": "Barang sampai dengan cepat, kualitas sangat bagus dan harga terjangkau. Puas dengan pembelian ini."
     }
     ```
   - Klik `Send`
   - Harapkan response 200 dengan sentiment dan key points

3. **Test GET /api/reviews**
   - Method: `GET`
   - URL: `http://localhost:6543/api/reviews`
   - Klik `Send`
   - Harapkan response dengan list semua reviews

### Contoh Test Cases

#### Test Case 1: Positive Review
```
POST /api/analyze-review
Body: {
  "review_text": "Produk sangat berkualitas, melampaui ekspektasi! Recommended!"
}
Expected Sentiment: positive
Expected Score: 85-100
```

#### Test Case 2: Negative Review
```
POST /api/analyze-review
Body: {
  "review_text": "Barang rusak saat tiba, kecewa dengan kualitasnya. Tidak akan beli lagi."
}
Expected Sentiment: negative
Expected Score: 0-30
```

#### Test Case 3: Neutral Review
```
POST /api/analyze-review
Body: {
  "review_text": "Produk standar, sesuai deskripsi di toko. Tidak ada kekurangan atau kelebihan."
}
Expected Sentiment: neutral
Expected Score: 40-60
```

## 🏗️ Project Structure

```
tugas-individu-3/
├── backend/
│   ├── app.py                 # Main Pyramid application
│   ├── models.py              # Database models (SQLAlchemy)
│   ├── ai_service.py          # Sentiment analysis & key point extraction
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example           # Environment variables template
│   └── venv/                  # Virtual environment
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js             # Main React component
│   │   ├── index.js           # React entry point
│   │   ├── index.css          # Styling
│   │   └── logo.svg
│   ├── package.json           # NPM dependencies
│   └── node_modules/
│
├── README.md                  # Documentation
└── postman_collection.json    # Postman test collection
```

## ⚠️ Error Handling & Tips

1. **Rate Limiting (Error 429)**
   - Jika menggunakan free tier Gemini/Hugging Face
   - Tunggu beberapa detik sebelum request berikutnya
   - Implementasi queue/delay di production

2. **Database Connection Error**
   - Pastikan PostgreSQL service sudah running
   - Verify DATABASE_URL di .env file
   - Check username/password PostgreSQL

3. **CORS Issues**
   - Backend sudah setup CORS untuk all origins
   - Jika tetap error, check browser console untuk detail error

4. **Loading States**
   - Frontend menampilkan spinner saat analysis
   - Hindari multiple submit clicks

5. **API Key Issues**
   - Pastikan API keys valid dan aktif
   - Check usage quota di console masing-masing service

## 🎨 Frontend Features

- ✅ Input form untuk review text
- ✅ Real-time sentiment analysis display
- ✅ Visual sentiment badges (positive/negative/neutral)
- ✅ Confidence score dengan progress bar
- ✅ Key points list
- ✅ Recent reviews display dengan pagination
- ✅ Loading indicators
- ✅ Error handling & success messages
- ✅ Responsive design (mobile-friendly)

## 📝 Database Schema

### Reviews Table
```sql
CREATE TABLE reviews (
  id SERIAL PRIMARY KEY,
  product_text TEXT NOT NULL,
  sentiment VARCHAR(50) NOT NULL,
  sentiment_score INTEGER,
  key_points TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🚀 Deployment

### Backend (Production)
```bash
# Gunakan gunicorn atau waitress
waitress-serve --host=0.0.0.0 --port=8000 app:main
```

### Frontend (Production)
```bash
npm run build
# Deploy folder build/ ke static hosting
```

## 🔐 Security Notes

- Environment variables tidak harus commit ke repository
- API keys disimpan dalam .env (jangan share!)
- CORS currently allows all origins (restrictify untuk production)
- Input validation sudah implemented
- SQL injection prevention via ORM (SQLAlchemy)

## 📞 Support & Debugging

Jika mengalami issues:
1. Check terminal logs di backend
2. Check browser console di frontend
3. Verify API keys and database connection
4. Test endpoints dengan Postman dulu sebelum frontend
5. Check network tab di browser DevTools

---

**Dibuat untuk tugas praktik PAW Semester 5** ✨

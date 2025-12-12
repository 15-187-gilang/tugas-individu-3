# 🧪 TESTING GUIDE - Product Review Analyzer

## Overview

Panduan lengkap untuk testing aplikasi Product Review Analyzer menggunakan Postman.

## Prerequisites

✅ Backend running di `http://localhost:6543`
✅ Frontend running di `http://localhost:3000`
✅ PostgreSQL database connected
✅ Postman installed

## 📥 Import Postman Collection

### Method 1: Import File
1. Buka Postman
2. Klik **File** → **Import**
3. Pilih file `postman_collection.json` dari folder project
4. Klik **Import**

### Method 2: Manual Setup
Jika import tidak berhasil, setup manual:

1. Buat **New Collection** bernama "Product Review Analyzer"
2. Tambahkan requests sesuai endpoints di bawah

## 🔗 API Endpoints Detail

### ✅ Endpoint 1: Analyze Review
**Menganalisis sentimen dan ekstraksi key points dari review baru**

- **Method**: `POST`
- **URL**: `http://localhost:6543/api/analyze-review`
- **Headers**:
  ```
  Content-Type: application/json
  ```
- **Request Body**:
  ```json
  {
    "review_text": "Produk sangat bagus dan memuaskan!"
  }
  ```

#### Test Case 1.1: Positive Review
**Input**:
```json
{
  "review_text": "Barang ini luar biasa! Kualitas premium, pengiriman cepat, dan harga terjangkau. Sangat merekomendasikan produk ini kepada semua orang. Akan beli lagi!"
}
```

**Expected Response** (200 OK):
```json
{
  "id": 1,
  "sentiment": "positive",
  "sentiment_score": 95,
  "key_points": [
    "kualitas premium",
    "pengiriman cepat",
    "harga terjangkau"
  ],
  "message": "Review analyzed and saved successfully"
}
```

**Verification Checklist**:
- ✅ Response code 200
- ✅ sentiment = "positive"
- ✅ sentiment_score >= 75
- ✅ key_points array tidak kosong
- ✅ id tersimpan di database

#### Test Case 1.2: Negative Review
**Input**:
```json
{
  "review_text": "Produk sangat mengecewakan! Kualitas buruk, tidak sesuai deskripsi, barang rusak saat tiba. Sangat tidak puas dan meminta refund. Jangan beli!"
}
```

**Expected Response** (200 OK):
```json
{
  "id": 2,
  "sentiment": "negative",
  "sentiment_score": 15,
  "key_points": [
    "kualitas buruk",
    "tidak sesuai deskripsi",
    "barang rusak"
  ],
  "message": "Review analyzed and saved successfully"
}
```

**Verification Checklist**:
- ✅ Response code 200
- ✅ sentiment = "negative"
- ✅ sentiment_score <= 30
- ✅ key_points menggambarkan masalah

#### Test Case 1.3: Neutral Review
**Input**:
```json
{
  "review_text": "Produk standar, sesuai dengan harga. Tidak ada kekurangan yang berarti tapi juga tidak ada kelebihan khusus. Cukup memuaskan untuk kebutuhan dasar."
}
```

**Expected Response** (200 OK):
```json
{
  "id": 3,
  "sentiment": "neutral",
  "sentiment_score": 50,
  "key_points": [
    "produk standar",
    "sesuai harga"
  ],
  "message": "Review analyzed and saved successfully"
}
```

**Verification Checklist**:
- ✅ Response code 200
- ✅ sentiment = "neutral"
- ✅ sentiment_score 40-60
- ✅ Data tersimpan dengan benar

#### Test Case 1.4: Long Review (Key Points Extraction)
**Input**:
```json
{
  "review_text": "Saya telah menggunakan produk ini selama tiga bulan dan sangat terkesan dengan kualitasnya. Desain yang elegan dan modern membuat produk ini cocok untuk berbagai acara. Material yang digunakan terasa premium dan tahan lama, tidak mudah rusak meskipun sering digunakan. Pengiriman sangat cepat, hanya membutuhkan waktu dua hari untuk sampai ke tangan saya. Packaging yang rapi dan aman membuat barang tiba dalam kondisi sempurna. Harga yang ditawarkan sangat kompetitif dibanding produk sejenis di tempat lain. Customer service juga responsif dan membantu ketika saya ada pertanyaan. Saya sangat merekomendasikan produk ini kepada semua teman dan keluarga saya. Akan membeli lagi di masa depan!"
}
```

**Expected Response** (200 OK):
```json
{
  "id": 4,
  "sentiment": "positive",
  "sentiment_score": 98,
  "key_points": [
    "desain elegan dan modern",
    "material premium dan tahan lama",
    "pengiriman cepat (2 hari)",
    "packaging aman",
    "harga kompetitif"
  ],
  "message": "Review analyzed and saved successfully"
}
```

**Verification Checklist**:
- ✅ Key points extracted 3-5 points
- ✅ Points akurat dan relevan
- ✅ Sentiment correct (positive)
- ✅ Score tinggi (85+)

#### Test Case 1.5: Error - Empty Review
**Input**:
```json
{
  "review_text": ""
}
```

**Expected Response** (400 Bad Request):
```json
{
  "error": "Review text is required"
}
```

**Verification Checklist**:
- ✅ Response code 400
- ✅ Error message jelas
- ✅ No data saved to database

#### Test Case 1.6: Error - Invalid JSON
**Input**:
```
invalid json format
```

**Expected Response** (400 Bad Request):
```json
{
  "error": "Invalid JSON format"
}
```

**Verification Checklist**:
- ✅ Response code 400
- ✅ Error handling proper

---

### ✅ Endpoint 2: Get All Reviews
**Mengambil semua review yang telah dianalisis**

- **Method**: `GET`
- **URL**: `http://localhost:6543/api/reviews`
- **Headers**:
  ```
  (none required)
  ```

#### Test Case 2.1: Get All Reviews
**Request**: No body needed

**Expected Response** (200 OK):
```json
{
  "reviews": [
    {
      "id": 1,
      "product_text": "Produk sangat bagus dan memuaskan!",
      "sentiment": "positive",
      "sentiment_score": 95,
      "key_points": ["bagus", "memuaskan"],
      "created_at": "2024-12-12T10:30:00"
    },
    {
      "id": 2,
      "product_text": "Produk mengecewakan...",
      "sentiment": "negative",
      "sentiment_score": 15,
      "key_points": ["buruk", "rusak"],
      "created_at": "2024-12-12T10:31:00"
    }
  ],
  "total": 2
}
```

**Verification Checklist**:
- ✅ Response code 200
- ✅ Reviews array berisi semua reviews
- ✅ Total count sesuai
- ✅ Data terurut dari terbaru (created_at)
- ✅ Semua fields present

#### Test Case 2.2: Get Reviews - Empty Database
**Scenario**: Jika database kosong/fresh start

**Expected Response** (200 OK):
```json
{
  "reviews": [],
  "total": 0
}
```

**Verification Checklist**:
- ✅ Response code 200
- ✅ Empty array returned
- ✅ Total = 0

---

## 🧪 Complete Test Workflow

### Workflow 1: Full Integration Test

1. **Start Fresh**
   ```
   POST /api/reviews → Get all (should be empty)
   ```

2. **Add Positive Review**
   ```
   POST /api/analyze-review
   Body: {positive review}
   Verify: sentiment="positive", score>75
   ```

3. **Add Negative Review**
   ```
   POST /api/analyze-review
   Body: {negative review}
   Verify: sentiment="negative", score<30
   ```

4. **Add Neutral Review**
   ```
   POST /api/analyze-review
   Body: {neutral review}
   Verify: sentiment="neutral", 40<score<60
   ```

5. **Get All Reviews**
   ```
   GET /api/reviews
   Verify: total=3, all reviews present
   ```

6. **Check Frontend**
   - Go to http://localhost:3000
   - Verify all 3 reviews displayed
   - Test input form with new review
   - Verify real-time update

---

## 📊 Test Cases Summary

| Test Case | Method | Endpoint | Expected Status | Purpose |
|-----------|--------|----------|-----------------|---------|
| 1.1 | POST | /api/analyze-review | 200 | Positive sentiment |
| 1.2 | POST | /api/analyze-review | 200 | Negative sentiment |
| 1.3 | POST | /api/analyze-review | 200 | Neutral sentiment |
| 1.4 | POST | /api/analyze-review | 200 | Long review & key points |
| 1.5 | POST | /api/analyze-review | 400 | Empty review error |
| 1.6 | POST | /api/analyze-review | 400 | Invalid JSON error |
| 2.1 | GET | /api/reviews | 200 | Get all reviews |
| 2.2 | GET | /api/reviews | 200 | Empty database |

---

## 🔍 Advanced Testing

### Performance Test

1. **Bulk Submit Test**
   - Submit 10 reviews rapidly
   - Check all successfully analyzed
   - No duplicate data
   - Response time < 5 seconds per review

2. **Database Integrity**
   ```sql
   SELECT COUNT(*) FROM reviews;
   SELECT * FROM reviews ORDER BY created_at DESC LIMIT 5;
   ```

### Stress Test

1. **Rapid Requests**
   ```bash
   # PowerShell
   for ($i=1; $i -le 5; $i++) {
     $body = @{"review_text"="Test review $i"} | ConvertTo-Json
     Invoke-RestMethod -Uri "http://localhost:6543/api/analyze-review" -Method POST -Body $body -ContentType "application/json"
   }
   ```

2. **Expected**: All requests successful, consistent responses

### CORS Test

1. **Browser Console Test**
   ```javascript
   fetch('http://localhost:6543/api/reviews')
     .then(r => r.json())
     .then(d => console.log(d))
   ```

2. **Expected**: Data returned without CORS errors

---

## 🚨 Error Scenarios & Troubleshooting

### Error: Connection Refused

**Symptom**: "Failed to connect to http://localhost:6543"
**Solution**:
1. Verify backend is running: `python app.py`
2. Check port 6543 not in use: `netstat -ano | findstr :6543`
3. Restart backend server

### Error: API Key Invalid

**Symptom**: "Invalid API key" in response
**Solution**:
1. Check GEMINI_API_KEY di .env
2. Verify API key active: https://ai.google.dev/
3. Check API quota tidak habis

### Error: Database Connection Failed

**Symptom**: "could not connect to server"
**Solution**:
1. Start PostgreSQL service
2. Verify DATABASE_URL di .env
3. Test connection: `psql -U postgres product_review_db`

### Error: 429 Too Many Requests

**Symptom**: "Rate limit exceeded"
**Solution**:
1. Wait 60 seconds
2. Reduce request frequency
3. Upgrade API plan jika perlu

---

## ✅ Final Verification Checklist

- [ ] All endpoints respond with correct status codes
- [ ] Sentiment analysis accurate (positive/negative/neutral)
- [ ] Confidence scores in valid range (0-100)
- [ ] Key points extracted correctly
- [ ] Data persisted to database
- [ ] GET endpoint returns all data
- [ ] Error handling working properly
- [ ] Frontend displays data correctly
- [ ] CORS working without issues
- [ ] Loading states display properly
- [ ] Pagination/sorting working
- [ ] No console errors in browser
- [ ] No errors in backend terminal

---

## 🎯 Testing Workflow Summary

1. **Setup**: Ensure all services running
2. **Test Endpoints**: Run all test cases in Postman
3. **Verify Data**: Check database has correct entries
4. **Test Frontend**: Manual testing in browser
5. **Edge Cases**: Test error scenarios
6. **Integration**: Full workflow test

---

## 📝 Test Report Template

```
Test Date: ______________
Tester: __________________
Environment: Windows/Mac

ENDPOINT TESTS:
[ ] POST /api/analyze-review - Positive Review: PASS/FAIL
[ ] POST /api/analyze-review - Negative Review: PASS/FAIL
[ ] POST /api/analyze-review - Neutral Review: PASS/FAIL
[ ] POST /api/analyze-review - Long Review: PASS/FAIL
[ ] POST /api/analyze-review - Error Cases: PASS/FAIL
[ ] GET /api/reviews: PASS/FAIL

DATABASE TESTS:
[ ] Data saved correctly: PASS/FAIL
[ ] Data retrieval correct: PASS/FAIL
[ ] No duplicates: PASS/FAIL

FRONTEND TESTS:
[ ] Form input working: PASS/FAIL
[ ] Results display correct: PASS/FAIL
[ ] Reviews list updating: PASS/FAIL
[ ] Error messages showing: PASS/FAIL

OVERALL: PASS/FAIL
NOTES: _____________________________
```

---

**Good luck with testing!** 🚀

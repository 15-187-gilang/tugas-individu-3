# 🚀 QUICK START GUIDE - Product Review Analyzer

## ⚡ Instant Setup (5 menit)

Ikuti langkah-langkah ini untuk langsung menjalankan aplikasi!

---

## STEP 1️⃣: Setup Database (5 min)

### Windows - Using pgAdmin (Recommended)
1. Download PostgreSQL dari: https://www.postgresql.org/download/windows/
2. Install dengan default settings
3. Buka **pgAdmin** (ter-install otomatis)
4. Buat database baru:
   - Right-click **Databases** → **Create** → **Database**
   - Name: `product_review_db`
   - Click **Save**

### Atau via Command Line
```powershell
psql -U postgres
CREATE DATABASE product_review_db;
\q
```

✅ Database ready!

---

## STEP 2️⃣: Backend Setup (5 min)

### 2.1 Open PowerShell dan masuk ke backend folder:
```powershell
cd "c:\ITERA\ITERA\KULIAH\SEMESTER 5\PAW\tuugas\tugas individu 3\backend"
```

### 2.2 Create Virtual Environment:
```powershell
python -m venv venv
```

### 2.3 Activate Virtual Environment:
```powershell
.\venv\Scripts\Activate.ps1
```

❌ **Jika error "cannot be loaded"**, jalankan dulu:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Ketik 'Y' dan Enter
```

Kemudian ulangi activate command.

### 2.4 Install Dependencies (wait 5-10 min):
```powershell
pip install -r requirements.txt
```

### 2.5 Setup Environment Variables:
1. Buat file `.env` di folder `backend/`:
```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/product_review_db
GEMINI_API_KEY=your_gemini_api_key_here
```

**Get Gemini API Key:**
1. Buka https://ai.google.dev/
2. Klik **Get API Key**
3. Login dengan Google
4. Klik **Create API Key in new project**
5. Copy key ke .env

(Optional: Hugging Face API tidak wajib untuk basic setup)

### 2.6 Run Backend:
```powershell
python app.py
```

✅ Terminal akan menampilkan:
```
🚀 Server running on http://localhost:6543
```

**BIARKAN TERMINAL INI TERBUKA!**

---

## STEP 3️⃣: Frontend Setup (5 min - New Terminal)

### 3.1 Open PowerShell Baru dan masuk ke frontend folder:
```powershell
cd "c:\ITERA\ITERA\KULIAH\SEMESTER 5\PAW\tuugas\tugas individu 3\frontend"
```

### 3.2 Install Dependencies:
```powershell
npm install
```

(Ini akan download ~200MB packages, tunggu hingga selesai)

### 3.3 Run Frontend:
```powershell
npm start
```

✅ Browser akan otomatis membuka:
```
http://localhost:3000
```

---

## STEP 4️⃣: Test dengan Postman (Optional - 2 min)

1. Download Postman: https://www.postman.com/downloads/
2. Install dan buka
3. File → Import
4. Pilih: `postman_collection.json` dari folder project
5. Klik requests untuk test

**Quick Test:**
- **POST** `http://localhost:6543/api/analyze-review`
  - Body: `{"review_text": "Produk bagus!"}`
  - Expect: sentiment & key points
  
- **GET** `http://localhost:6543/api/reviews`
  - Expect: list semua reviews

---

## ✅ Done! Aplikasi Ready!

Sekarang bisa:
1. ✅ Masuk ke http://localhost:3000
2. ✅ Input product review
3. ✅ Lihat sentiment analysis real-time
4. ✅ Lihat key points yang di-extract
5. ✅ Lihat history reviews

---

## 🔧 Troubleshooting

### Backend error "ModuleNotFoundError"
```powershell
# Make sure venv is activated
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### Frontend error "npm: not recognized"
- Install Node.js dari: https://nodejs.org/
- Restart PowerShell
- Ulangi `npm install`

### Port 3000 already in use
```powershell
# Kill node process
Get-Process | Where-Object {$_.Name -eq "node"} | Stop-Process -Force
npm start
```

### Database connection error
1. Verify PostgreSQL running
2. Check `.env` DATABASE_URL benar
3. Database `product_review_db` ada?

### API key error
1. Double-check `.env` file
2. Verify API key dari https://ai.google.dev/
3. Make sure API key tidak expired

---

## 📂 Project Files

```
tugas-individu-3/
├── backend/
│   ├── app.py              ← Main backend
│   ├── models.py           ← Database models
│   ├── ai_service.py       ← AI services
│   ├── requirements.txt    ← Dependencies
│   ├── .env.example        ← Env template
│   └── venv/               ← Virtual env (create locally)
│
├── frontend/
│   ├── src/
│   │   ├── App.js          ← Main React
│   │   ├── index.js
│   │   └── index.css
│   ├── public/index.html
│   ├── package.json
│   └── node_modules/       ← Dependencies (create locally)
│
├── README.md               ← Full documentation
├── SETUP_INSTRUCTIONS.md   ← Detailed setup guide
├── TESTING_GUIDE.md        ← Testing documentation
├── POSTMAN_TESTING.md      ← Postman reference
├── PROJECT_SUMMARY.md      ← Project overview
├── ARCHITECTURE.md         ← Architecture diagram
└── postman_collection.json ← Postman tests
```

---

## 🎯 Features Overview

### Input & Analysis
- ✅ Text form untuk product review
- ✅ Sentiment analysis (positive/negative/neutral)
- ✅ Confidence score (0-100%)
- ✅ Key points extraction (3-5 points)

### Display
- ✅ Visual sentiment badges (color-coded)
- ✅ Score progress bar
- ✅ Key points list
- ✅ Recent reviews history

### Backend
- ✅ POST /api/analyze-review
- ✅ GET /api/reviews
- ✅ Error handling
- ✅ CORS enabled

### Database
- ✅ PostgreSQL integration
- ✅ Data persistence
- ✅ Automatic timestamps

### AI
- ✅ Hugging Face sentiment
- ✅ Google Gemini key points
- ✅ Real-time analysis

---

## 📊 API Endpoints

### 1. Analyze Review
```
POST http://localhost:6543/api/analyze-review

Request:
{
  "review_text": "Produk sangat bagus!"
}

Response:
{
  "id": 1,
  "sentiment": "positive",
  "sentiment_score": 95,
  "key_points": ["sangat bagus"],
  "message": "Review analyzed and saved successfully"
}
```

### 2. Get Reviews
```
GET http://localhost:6543/api/reviews

Response:
{
  "reviews": [ {...}, {...} ],
  "total": 2
}
```

---

## ⏱️ Timeline

| Step | Time | What to do |
|------|------|-----------|
| 1 | 5 min | Create PostgreSQL database |
| 2 | 10 min | Install & run backend |
| 3 | 5 min | Install & run frontend |
| 4 | 2 min | Test dengan Postman |
| **Total** | **~20 min** | **Semuanya ready!** |

---

## 🎓 What You Have

✅ Full-stack web application
✅ Backend API dengan 2 endpoints
✅ React frontend yang responsive
✅ PostgreSQL database integration
✅ AI sentiment analysis
✅ AI key point extraction
✅ Postman collection untuk testing
✅ Complete documentation

---

## 📝 Documentation Files

- **README.md** - Project overview & general info
- **SETUP_INSTRUCTIONS.md** - Detailed step-by-step guide
- **TESTING_GUIDE.md** - Comprehensive testing scenarios
- **POSTMAN_TESTING.md** - Postman quick reference
- **PROJECT_SUMMARY.md** - Complete project details
- **ARCHITECTURE.md** - System architecture & diagrams

Baca sesuai kebutuhan!

---

## 🚀 Next Steps

1. Follow steps di atas untuk setup
2. Buka browser ke http://localhost:3000
3. Input review dan test
4. Import postman_collection.json untuk API testing
5. Check database dengan pgAdmin

---

## 💡 Tips

- Keep 3 terminals open: (1) Backend (2) Frontend (3) for commands
- Check browser console (F12) jika ada error di frontend
- Check backend terminal untuk error messages
- Jangan lupa .env file dengan GEMINI_API_KEY
- Database harus running sebelum backend start

---

## ✨ Done!

Selamat! 🎉 Aplikasi Anda sudah ready untuk use dan testing!

Jika ada pertanyaan, lihat dokumentasi files atau troubleshooting section.

**Happy coding!** 🚀

---

Created: December 12, 2024
Status: ✅ COMPLETE & READY TO USE

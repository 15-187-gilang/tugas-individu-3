# SETUP INSTRUCTIONS

## 🔧 Langkah-Langkah Setup Lengkap

### STEP 1: Setup Database PostgreSQL

#### Windows:
1. Download PostgreSQL dari https://www.postgresql.org/download/windows/
2. Install dengan default settings, catat username dan password (biasanya postgres/postgres)
3. Setelah selesai, buka pgAdmin (aplikasi yang ter-install)
4. Login dengan username/password
5. Buat database baru:
   - Right-click pada "Databases" → "Create" → "Database"
   - Name: `product_review_db`
   - Click Save
6. Verify database sudah terbuat

#### Atau via Command Line:
```bash
psql -U postgres
CREATE DATABASE product_review_db;
\l  # List databases untuk verify
\q  # Quit
```

### STEP 2: Setup Backend

#### 2.1 Buka Terminal PowerShell dan navigasi ke backend folder:
```powershell
cd "c:\ITERA\ITERA\KULIAH\SEMESTER 5\PAW\tuugas\tugas individu 3\backend"
```

#### 2.2 Create Virtual Environment:
```powershell
python -m venv venv
```

#### 2.3 Activate Virtual Environment:
```powershell
.\venv\Scripts\Activate.ps1
```

Jika error "cannot be loaded because running scripts is disabled", jalankan:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Kemudian ulangi activate command.

#### 2.4 Install Dependencies:
```powershell
pip install -r requirements.txt
```
Proses ini akan memakan waktu 5-10 menit (termasuk download model ML)

#### 2.5 Setup Environment Variables:
- Copy `.env.example` menjadi `.env`
- Edit `.env` dan isi dengan konfigurasi:

```
DATABASE_URL=postgresql://postgres:password@localhost:5432/product_review_db
GEMINI_API_KEY=your_actual_api_key_here
HUGGING_FACE_API_KEY=your_actual_api_key_here
```

**Dapatkan API Keys:**

**Gemini API Key:**
1. Kunjungi https://ai.google.dev/
2. Klik "Get API Key"
3. Login dengan Google account
4. Klik "Create API Key in new project"
5. Copy API key ke .env

**Hugging Face API Key (Optional):**
1. Kunjungi https://huggingface.co/settings/tokens
2. Klik "New token"
3. Pilih "read" permission
4. Copy token ke .env

#### 2.6 Run Backend Server:
```powershell
python app.py
```

Output yang diharapkan:
```
🚀 Server running on http://localhost:6543
```

Server akan terus running. Biarkan terminal ini tetap terbuka.

### STEP 3: Setup Frontend (di Terminal Baru)

#### 3.1 Buka Terminal PowerShell Baru dan navigasi ke frontend:
```powershell
cd "c:\ITERA\ITERA\KULIAH\SEMESTER 5\PAW\tuugas\tugas individu 3\frontend"
```

#### 3.2 Install Dependencies:
```powershell
npm install
```
Ini akan download semua packages (~200MB), tunggu hingga selesai.

#### 3.3 Start Frontend Development Server:
```powershell
npm start
```

Browser akan otomatis membuka `http://localhost:3000`

Frontend siap digunakan!

### STEP 4: Test dengan Postman

#### 4.1 Download Postman
- Download dari https://www.postman.com/downloads/
- Install dan buka aplikasi

#### 4.2 Import Collection
- File → Import
- Pilih `postman_collection.json` dari folder project
- Atau klik tombol "Import" dan paste link ke file

#### 4.3 Test Endpoints

**Test 1: Analyze Review (POST)**
```
URL: http://localhost:6543/api/analyze-review
Method: POST
Headers: Content-Type: application/json
Body:
{
  "review_text": "Produk sangat bagus dan memuaskan!"
}
```
Expected Response: 200 OK dengan sentiment dan key points

**Test 2: Get All Reviews (GET)**
```
URL: http://localhost:6543/api/reviews
Method: GET
```
Expected Response: 200 OK dengan list reviews

### STEP 5: Verifikasi Semuanya Berjalan

Checklist:
- ✅ PostgreSQL service running
- ✅ Backend server running di http://localhost:6543
- ✅ Frontend running di http://localhost:3000
- ✅ Database connected (check backend terminal)
- ✅ Postman collection imported
- ✅ Test endpoints successful

## 🔍 Troubleshooting

### Backend tidak bisa start

**Error: "ModuleNotFoundError"**
- Solution: Pastikan virtual environment activated dan semua packages ter-install
  ```powershell
  .\venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  ```

**Error: "could not connect to server"**
- Solution: Database tidak running
  ```powershell
  # Windows: Start PostgreSQL dari Services atau pgAdmin
  ```

**Error: "API key invalid"**
- Solution: Check .env file, pastikan API key sudah benar

### Frontend tidak bisa start

**Error: "npm: The term 'npm' is not recognized"**
- Solution: Node.js belum installed
  - Download dari https://nodejs.org/
  - Install LTS version
  - Restart terminal

**Error: "Port 3000 already in use"**
- Solution: Kill process atau gunakan port lain
  ```powershell
  # Kill process di port 3000
  Get-Process | Where-Object {$_.Name -eq "node"} | Stop-Process -Force
  
  # Atau set PORT environment variable
  $env:PORT=3001; npm start
  ```

### Database connection error

**Error: "FATAL: Ident authentication failed"**
- Solution: Check DATABASE_URL di .env
  ```
  DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/product_review_db
  ```

### API endpoints tidak respond

**Error: "CORS error" atau "Failed to fetch"**
- Solution: Backend harus running
  ```powershell
  cd backend
  python app.py  # harus running di terminal
  ```

**Error: 429 Too Many Requests**
- Solution: API rate limit terlampaui
  - Wait a few seconds
  - Atau gunakan paid API plan

## 📊 Testing Scenarios

### Scenario 1: Positive Review
```json
{
  "review_text": "Barang kualitas premium! Pengiriman cepat, packaging rapi. Sangat puas, akan beli lagi!"
}
```
Expected: positive sentiment, high score (85-100)

### Scenario 2: Negative Review
```json
{
  "review_text": "Produk tidak sesuai deskripsi! Kualitas jelek, rusak saat tiba. Sangat kecewa dan minta refund!"
}
```
Expected: negative sentiment, low score (0-30)

### Scenario 3: Neutral Review
```json
{
  "review_text": "Produk standar, tidak ada yang istimewa. Sesuai harga yang dibayar. Bisa dipertimbangkan."
}
```
Expected: neutral sentiment, medium score (40-60)

### Scenario 4: Long Review
```json
{
  "review_text": "Saya membeli produk ini karena banyak review positif. Setelah digunakan selama seminggu, saya sangat terkesan dengan kualitas dan durabilitas produk. Material yang digunakan terasa premium dan tidak mudah rusak. Desainnya juga sangat menarik dan cocok dengan gaya hidup modern. Harga memang tidak murah tapi sebanding dengan kualitas yang diterima. Saya merekomendasikan produk ini kepada siapa saja yang mencari kualitas terbaik."
}
```
Expected: positive sentiment dengan multiple key points

## ✨ Features Verification

Setelah semua berjalan, verifikasi fitur-fitur berikut:

- [ ] Form input di React working
- [ ] Sentiment analysis returns correct sentiment
- [ ] Score bar menampilkan nilai 0-100
- [ ] Key points ditampilkan dengan benar
- [ ] Data tersimpan ke database
- [ ] GET /api/reviews menampilkan history reviews
- [ ] Loading spinner muncul saat analyzing
- [ ] Error messages muncul dengan baik
- [ ] Frontend responsive di mobile

## 📝 Database Verification

Untuk verify data tersimpan di database:

```bash
psql -U postgres product_review_db
\d reviews  # Lihat structure table
SELECT * FROM reviews;  # Lihat semua data
```

## 🎉 Done!

Jika semua langkah sudah selesai tanpa error, aplikasi Anda sudah siap digunakan!

---

**Happy Testing!** 🚀

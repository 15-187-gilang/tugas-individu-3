# API Testing dengan Postman - Quick Reference

## Quick Commands untuk Testing di PowerShell

### Test 1: Analyze Positive Review
```powershell
$uri = "http://localhost:6543/api/analyze-review"
$body = @{
    review_text = "Produk sangat bagus dan memuaskan!"
} | ConvertTo-Json

Invoke-RestMethod -Uri $uri -Method POST -Body $body -ContentType "application/json"
```

### Test 2: Analyze Negative Review
```powershell
$uri = "http://localhost:6543/api/analyze-review"
$body = @{
    review_text = "Produk rusak dan mengecewakan!"
} | ConvertTo-Json

Invoke-RestMethod -Uri $uri -Method POST -Body $body -ContentType "application/json"
```

### Test 3: Get All Reviews
```powershell
$uri = "http://localhost:6543/api/reviews"
Invoke-RestMethod -Uri $uri -Method GET
```

### Test 4: Save Responses to File
```powershell
$uri = "http://localhost:6543/api/reviews"
$response = Invoke-RestMethod -Uri $uri -Method GET
$response | ConvertTo-Json | Out-File "reviews_response.json"
```

## Testing Sequence

1. Start Backend
   ```powershell
   cd backend
   .\venv\Scripts\Activate.ps1
   python app.py
   ```

2. Open Postman dan run collection requests

3. Atau gunakan PowerShell commands di atas

## Expected Results

✅ POST /api/analyze-review returns:
- id (integer)
- sentiment (positive/negative/neutral)
- sentiment_score (0-100)
- key_points (array)
- message

✅ GET /api/reviews returns:
- reviews array with all review objects
- total count

✅ Error handling:
- Empty review returns 400
- Invalid JSON returns 400
- Server errors return 500

## Troubleshooting Commands

### Check if backend is running
```powershell
Test-NetConnection localhost -Port 6543
```

### Kill process on port 6543
```powershell
Get-Process | Where-Object {$_.Name -eq "python"} | Stop-Process -Force
```

### Test database connection
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -c "from models import get_db_session; session, engine = get_db_session(); print('Database connected!'); session.close(); engine.dispose()"
```

### Check installed packages
```powershell
pip list
```

## Common HTTP Status Codes

- 200 OK - Request successful
- 400 Bad Request - Invalid input
- 500 Internal Server Error - Server error
- 429 Too Many Requests - Rate limit exceeded

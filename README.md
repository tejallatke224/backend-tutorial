# FastAPI Hello World (sample)

This is a minimal FastAPI example.

Files added:
- `main.py` : FastAPI application with example GET/POST endpoints
- `requirements.txt` : dependencies

Quick start (Windows PowerShell):

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the development server with `uvicorn`:

```powershell
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

4. Test the endpoints:

GET root (browser or PowerShell):

```powershell
Invoke-RestMethod http://127.0.0.1:8000/
```

GET item:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/items/42
```

POST item (PowerShell example):

```powershell
$body = @{ name = 'Sample'; price = 9.99; is_offer = $true } | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:8000/items/ -Method Post -Body $body -ContentType 'application/json'
```

Open the automatic interactive docs at `http://127.0.0.1:8000/docs`.
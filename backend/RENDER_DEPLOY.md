# Deploy FastAPI + Firestore REST API en Render sin Docker

Root Directory:
backend

Build Command:
pip install -r requirements.txt

Start Command:
uvicorn src.main:app --host 0.0.0.0 --port $PORT

Health Check Path:
/health

Variables en Render:
FIREBASE_PROJECT_ID
FIREBASE_WEB_API_KEY
FIRESTORE_COLLECTION

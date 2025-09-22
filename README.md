Run backend:
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

Run frontend:
cd frontend
npm install
npm start

Open http://localhost:3000

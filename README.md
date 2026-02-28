python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload //python3 -m uvicorn app.main:app --reload
POST /api/v1/parse-cv 
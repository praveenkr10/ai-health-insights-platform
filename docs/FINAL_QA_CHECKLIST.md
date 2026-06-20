# Final QA Checklist

This checklist confirms the AI Health Insights Platform is working as a portfolio-ready project.

## Backend Checks

Run backend locally:

cd backend
source venv/bin/activate
uvicorn app.main:app --reload

Check:

- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/docs

Expected health response:

{
  "status": "OK"
}

## Backend Test Checks

Run:

cd backend
python -m pytest

Expected:

All tests should pass.

## Frontend Checks

Run frontend:

cd frontend
npm install
npm run dev

Open:

http://localhost:5173

Check:

- Home page loads
- Backend health check works
- Register works
- Login works
- Dashboard loads
- Logout works
- Symptom log can be created
- Sleep log can be created
- Analytics summary appears
- Advanced analytics section appears
- ML prediction form works

## Docker Checks

Run:

docker compose build
docker compose up

Check:

- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/docs

Stop:

Control + C
docker compose down

## PostgreSQL Docker Check

Run:

docker compose -f docker-compose.yml -f docker-compose.postgres.yml up --build

Check:

- http://127.0.0.1:8000/health

Stop:

Control + C
docker compose -f docker-compose.yml -f docker-compose.postgres.yml down

## GitHub Safety Checks

Make sure these are not committed:

- backend/.env
- backend/venv/
- backend/health_insights.db
- frontend/.env
- frontend/node_modules/
- frontend/dist/
- cache folders
- generated ML model files
- generated ML data files

Run:

git status

Expected:

nothing to commit, working tree clean

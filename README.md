# Smart Trade Blotter

Real-time equity trade monitoring application with statistical and ML-based anomaly detection.

## Structure

- `backend/`: FastAPI REST API and WebSocket server.
- `frontend/`: React (Vite) single-page application.

## Getting Started

### Local Setup (Windows)
Run `setup.bat` at the project root to create the Python virtual environment and install requirements:
```cmd
setup.bat
```

### Local Setup (Mac/Linux)
Run `setup.sh` at the project root:
```bash
chmod +x setup.sh
./setup.sh
```

### Running Backend
Activate the virtual environment and run the backend dev server:
```bash
cd backend
source venv/bin/activate  # on Windows: venv\Scripts\activate
uvicorn main:app --reload
```
The backend API documentation will be available at [http://localhost:8000/docs](http://localhost:8000/docs).

### Running Frontend
```bash
cd frontend
npm install
npm run dev
```
The frontend dev server will start at [http://localhost:3000](http://localhost:3000).

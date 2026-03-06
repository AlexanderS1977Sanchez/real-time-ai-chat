# Real Time AI Chat

Real-time chat application with FastAPI, WebSockets, Gemini AI, and SQLite.

## Features
- User registration and login
- Real-time chat with WebSockets
- Rooms
- SQLite message persistence
- Gemini AI replies

## Setup

### Backend
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py

Frontend

The frontend is served by FastAPI from the frontend/ folder.
Open:

http://localhost:8000

Gemini

Add your Gemini API key in backend/.env.

Default URLs

API: http://localhost:8000/api

WebSocket: ws://localhost:8000/ws/chat/{room_id}/{user_id}


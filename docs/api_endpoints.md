# API Endpoints

## Auth
- POST /api/auth/register
- POST /api/auth/login

## Users
- GET /api/users/me
- GET /api/users/

## Chat
- POST /api/chat/rooms
- GET /api/chat/rooms
- GET /api/chat/rooms/{room_id}/messages
- POST /api/chat/messages

## AI
- POST /api/ai/ask

## WebSocket
- WS /ws/chat/{room_id}/{user_id}
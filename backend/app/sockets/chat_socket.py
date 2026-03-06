from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.core.websocket_manager import manager
from app.database import SessionLocal
from app.services.chat_service import save_ai_message, save_user_message
from app.services.gemini_service import gemini_service


router = APIRouter()


@router.websocket("/ws/chat/{room_id}/{user_id}")
async def chat_socket(websocket: WebSocket, room_id: int, user_id: int):
    await manager.connect(room_id, websocket)
    db = SessionLocal()

    try:
        await manager.broadcast(
            room_id,
            {
                "type": "system",
                "message": f"User {user_id} connected",
                "room_id": room_id,
            },
        )

        while True:
            data = await websocket.receive_json()
            content = data.get("content", "").strip()

            if not content:
                continue

            message = save_user_message(db, room_id, user_id, content)

            await manager.broadcast(
                room_id,
                {
                    "type": "message",
                    "id": message.id,
                    "room_id": room_id,
                    "user_id": user_id,
                    "content": content,
                    "is_ai": False,
                    "created_at": str(message.created_at),
                },
            )

            if data.get("ask_ai", False) or content.startswith("@ai "):
                ai_input = content.replace("@ai ", "", 1)

                ai_text = gemini_service.generate_response(ai_input)
                ai_message = save_ai_message(db, room_id, ai_text)

                await manager.broadcast(
                    room_id,
                    {
                        "type": "message",
                        "id": ai_message.id,
                        "room_id": room_id,
                        "user_id": None,
                        "content": ai_text,
                        "is_ai": True,
                        "created_at": str(ai_message.created_at),
                    },
                )

    except WebSocketDisconnect:
        manager.disconnect(room_id, websocket)
        try:
            await manager.broadcast(
                room_id,
                {
                    "type": "system",
                    "message": f"User {user_id} disconnected",
                    "room_id": room_id,
                },
            )
        except Exception:
            pass

    except Exception:
        manager.disconnect(room_id, websocket)
        try:
            await websocket.close()
        except Exception:
            pass

    finally:
        manager.disconnect(room_id, websocket)
        db.close()
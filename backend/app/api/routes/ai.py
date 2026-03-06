from fastapi import APIRouter

from app.schemas.ai import AIRequest, AIResponse
from app.services.gemini_service import gemini_service


router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/ask", response_model=AIResponse)
def ask_ai(payload: AIRequest):
    response = gemini_service.generate_response(payload.message)
    return {"response": response}
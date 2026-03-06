import google.generativeai as genai

from app.config import settings
from app.core.prompts import SYSTEM_PROMPT


class GeminiService:
    def __init__(self):
        self.enabled = bool(settings.gemini_api_key)
        self.model = None

        if self.enabled:
            try:
                genai.configure(api_key=settings.gemini_api_key)
                self.model = genai.GenerativeModel(settings.gemini_model)
            except Exception:
                self.enabled = False
                self.model = None

    def generate_response(self, message: str) -> str:
        if not self.enabled or self.model is None:
            return "Gemini is not available right now."

        try:
            prompt = f"{SYSTEM_PROMPT}\n\nUser: {message}\nAssistant:"
            response = self.model.generate_content(prompt)
            text = getattr(response, "text", None)
            return (text or "I could not generate a response right now.").strip()
        except Exception as e:
            error_text = str(e)

            if "quota" in error_text.lower() or "resourceexhausted" in error_text.lower() or "429" in error_text:
                return "Gemini quota exceeded. Try again later or use another API key."

            return "Gemini is temporarily unavailable."


gemini_service = GeminiService()
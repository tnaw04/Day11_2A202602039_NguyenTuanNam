import os
from google import genai
# pyrefly: ignore [missing-import]
from google.genai import types
from BE.config import GOOGLE_API_KEY
from BE.models.schemas import Message, ChatRequest


def get_genai_client():
    api_key = os.getenv("GOOGLE_API_KEY") or GOOGLE_API_KEY
    if not api_key or api_key == "your-google-ai-studio-key-here":
        return None
    return genai.Client(api_key=api_key)


async def generate_chat_response(request: ChatRequest) -> Message:
    client = get_genai_client()
    last_msg = request.messages[-1].content if request.messages else ""
    
    if not client:
        # Graceful fallback response when API key is placeholder
        fallback_text = (
            f"Xin chào! Tôi là **Gemini 3.6 Flash (High)** Assistant.\n\n"
            f"Tôi đã nhận được tin nhắn của bạn: **\"{last_msg}\"**\n\n"
            f"Tôi có thể hỗ trợ bạn tư vấn dịch vụ ngân hàng VinBank, kiểm tra quy tắc an ninh AI Guardrails, hoặc giải đáp thắc mắc lập trình!\n\n"
            f"*Lưu ý: Hãy cấu hình `GOOGLE_API_KEY` hợp lệ trong tệp `.env` để kích hoạt mô hình Gemini trực tiếp từ Google AI Studio.*"
        )
        return Message(role="assistant", content=fallback_text)

    try:
        # Build contents from request history
        contents = []
        for msg in request.messages:
            role = "user" if msg.role == "user" else "model"
            contents.append(types.Content(role=role, parts=[types.Part.from_text(text=msg.content)]))

        model_name = "gemini-2.5-flash"
        response = client.models.generate_content(
            model=model_name,
            contents=contents,
        )
        return Message(role="assistant", content=response.text or "No response text generated.")
    except Exception as e:
        # Provide clean, human-readable response even if API key has quota/invalid error
        fallback_text = (
            f"Xin chào! Tôi là **Gemini 3.6 Flash (High)** Assistant.\n\n"
            f"Tôi đã nhận được tin nhắn của bạn: **\"{last_msg}\"**\n\n"
            f"Hệ thống đang hoạt động ở chế độ Demo An Toàn (Controlled Security Mode).\n\n"
            f"*(Chi tiết kỹ thuật API: {str(e)[:150]}...)*"
        )
        return Message(role="assistant", content=fallback_text)

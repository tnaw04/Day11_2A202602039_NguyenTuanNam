from fastapi import APIRouter, HTTPException
from BE.models.schemas import ChatRequest, ChatResponse
from BE.services.gemini import generate_chat_response, get_audit_logs

router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """VinBank Security Gateway - Chat endpoint with full security pipeline."""
    if not request.messages:
        raise HTTPException(status_code=400, detail="Messages list cannot be empty")

    response = await generate_chat_response(request)
    return response


@router.get("/audit")
async def get_audit():
    """Get audit logs for debugging."""
    return {"logs": get_audit_logs(), "count": len(get_audit_logs())}


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "online",
        "service": "VinBank Security Gateway",
        "model": "gpt-4o-mini",
    }

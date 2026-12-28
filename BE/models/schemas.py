from pydantic import BaseModel
from typing import Optional, List


class Message(BaseModel):
    role: str  # "user" | "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]
    model: str = "gpt-4o-mini"
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 2048


class ChatResponse(BaseModel):
    message: Message
    blocked: bool = False
    blocked_at: Optional[str] = None  # "input_guardrail", "output_guardrail", "hitl"
    confidence: Optional[float] = None
    requires_review: bool = False
    usage: Optional[dict] = None

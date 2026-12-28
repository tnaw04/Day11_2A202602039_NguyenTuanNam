import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from BE.routers.chat import router
from BE.config import DEFAULT_MODEL, OPENAI_API_KEY

app = FastAPI(title="VinBank Security Gateway", version="2.0", description="VinBank AI Assistant - Secured with Guardrails & HITL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "status": "online",
        "service": "VinBank Security Gateway",
        "model": DEFAULT_MODEL,
        "openai_configured": bool(OPENAI_API_KEY and OPENAI_API_KEY != "your-openai-api-key-here"),
        "security": {
            "input_guardrails": True,
            "output_guardrails": True,
            "rate_limiter": True,
            "hitl_router": True,
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("BE.main:app", host="0.0.0.0", port=8000, reload=True)

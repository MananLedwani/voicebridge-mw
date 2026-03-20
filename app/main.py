from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.stt_routes import speech_to_text_router
from app.api.mt_routes import text_to_text_router
from app.api.tts_routes import text_to_speech_router

app = FastAPI(title="VoiceBridge Gateway API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL, "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(speech_to_text_router)
app.include_router(text_to_text_router)
app.include_router(text_to_speech_router)

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "VoiceBridge Gateway API"}
from fastapi import APIRouter
from app.schemas.requests import TTSRequest
from app.schemas.responses import AudioResponse
from app.services.engine_client import call_processing_engine

text_to_speech_router = APIRouter(prefix="/text-to-speech", tags=["TTS"])

@text_to_speech_router.post("/sanskrit", response_model=AudioResponse)
async def translate_text_to_sanskrit_speech(request: TTSRequest):
    payload = {"text": request.text, "target_lang": "sa"}
    result = await call_processing_engine("/process/tts", payload)
    return result

@text_to_speech_router.post("/hindi", response_model=AudioResponse)
async def translate_text_to_hindi_speech(request: TTSRequest):
    payload = {"text": request.text, "target_lang": "hi"}
    result = await call_processing_engine("/process/tts", payload)
    return result
from fastapi import APIRouter, UploadFile, File
from app.utils.file_handlers import encode_upload_file_to_base64
from app.services.engine_client import call_processing_engine
from app.schemas.responses import TextResponse

speech_to_text_router = APIRouter(prefix="/speech-to-text", tags=["STT"])

@speech_to_text_router.post("/sanskrit", response_model=TextResponse)
async def translate_speech_to_sanskrit_text(file: UploadFile = File(...), audio_format: str = "wav"):
    base64_audio = await encode_upload_file_to_base64(file)
    payload = {"audio_base64": base64_audio, "source_lang": "sa", "audio_format": audio_format}
    result = await call_processing_engine("/process/stt", payload)
    return result

@speech_to_text_router.post("/hindi", response_model=TextResponse)
async def translate_speech_to_hindi_text(file: UploadFile = File(...), audio_format: str = "wav"):
    base64_audio = await encode_upload_file_to_base64(file)
    payload = {"audio_base64": base64_audio, "source_lang": "hi", "audio_format": audio_format}
    result = await call_processing_engine("/process/stt", payload)
    return result
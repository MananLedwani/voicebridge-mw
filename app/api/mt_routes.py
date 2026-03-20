from fastapi import APIRouter, status
from app.schemas.requests import TextToTextTranslationRequest
from app.schemas.responses import TextResponse
from app.services.engine_client import call_processing_engine

text_to_text_router = APIRouter(prefix="/text-to-text", tags=["MT"])

@text_to_text_router.post("/sanskrit", status_code=status.HTTP_201_CREATED, response_model=TextResponse)
async def translate_text_to_sanskrit(request: TextToTextTranslationRequest):
    payload = {"text": request.text, "source_lang": "hi", "target_lang": "sa"}
    result = await call_processing_engine("/process/mt", payload)
    return result

@text_to_text_router.post("/hindi", status_code=status.HTTP_201_CREATED, response_model=TextResponse)
async def translate_text_to_hindi(request: TextToTextTranslationRequest):
    payload = {"text": request.text, "source_lang": "sa", "target_lang": "hi"}
    result = await call_processing_engine("/process/mt", payload)
    return result
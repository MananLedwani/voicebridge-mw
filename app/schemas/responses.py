from pydantic import BaseModel

class TextResponse(BaseModel):
    text: str

class AudioResponse(BaseModel):
    audio_base64: str
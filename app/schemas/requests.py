from pydantic import BaseModel, Field

class TextToTextTranslationRequest(BaseModel):
    text: str = Field(min_length=1)

class TTSRequest(BaseModel):
    text: str = Field(min_length=1)
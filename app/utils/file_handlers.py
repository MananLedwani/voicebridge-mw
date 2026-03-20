import base64
from fastapi import UploadFile

async def encode_upload_file_to_base64(file: UploadFile) -> str:
    audio_bytes = await file.read()
    base64_string = base64.b64encode(audio_bytes).decode('utf-8')
    return base64_string
import httpx
from fastapi import HTTPException
from app.core.config import settings

async def call_processing_engine(endpoint: str, payload: dict) -> dict:
    url = f"{settings.PROCESSING_ENGINE_URL}{endpoint}"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=e.response.status_code, detail=f"Engine Error: {e.response.text}")
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Failed to connect to Processing Engine: {str(e)}")
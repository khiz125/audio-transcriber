from fastapi import APIRouter, HTTPException, UploadFile, File
import tempfile
import os
import torch
from app.services.transcriber import get_transcriber

router = APIRouter()

@router.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(await file.read())
            path = tmp.name

        t = get_transcriber()
        
        try:
            return t.transcribe(path)

        except RuntimeError as e:
            if "CUDA" in str(e):
                torch.cuda.empty_cache()
                return t.transcribe(path)
            raise
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if path and os.path.exists(path):
            os.remove(path)

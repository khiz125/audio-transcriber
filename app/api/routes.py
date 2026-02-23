from fastapi import APIRouter, UploadFile, File
import tempfile
from app.services.transcriber import Transcriber

router = APIRouter()
transcriber = None

def get_transcriber():
    global transcriber
    if transcriber is None:
        print("Loading Whisper model...")
        transcriber = Transcriber()
    return transcriber

@router.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(await file.read())
        path = tmp.name

    t = get_transcriber()
    result = t.transcribe(path)
    return result

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Audio transcribe API")
app.include_router(router)

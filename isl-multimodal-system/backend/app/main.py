from fastapi import FastAPI
from app.api.routes_text import router as text_router

app = FastAPI(title="ISL Multimodal System")

app.include_router(text_router)

@app.get("/")
def home():
    return {"message": "ISL Multimodal Backend Running"}

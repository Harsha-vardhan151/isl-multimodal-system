from fastapi import FastAPI

app = FastAPI(title="ISL Multimodal System")

@app.get("/")
def home():
    return {"message": "ISL Multimodal Backend Running"}

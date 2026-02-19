from fastapi import APIRouter
from app.services.text_to_isl import english_to_isl

router = APIRouter()

@router.post("/text-to-isl")
def text_to_isl_api(payload: dict):
    text = payload.get("text")
    isl_output = english_to_isl(text)
    return {"isl_gloss": isl_output}

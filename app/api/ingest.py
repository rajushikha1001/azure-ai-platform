from fastapi import APIRouter, UploadFile
from app.services.doc_service import extract_text
from app.services.speech_service import speech_to_text
from app.services.openai_service import get_embedding
from app.services.search_service import insert_doc

router = APIRouter()

@router.post("/upload/doc")
async def upload_doc(file: UploadFile):
    text = extract_text(await file.read())
    emb = get_embedding(text)
    insert_doc(text, emb)
    return {"status":"indexed"}


@router.post("/upload/audio")
async def upload_audio(file: UploadFile):
    with open("temp.wav","wb") as f:
        f.write(await file.read())
    text = speech_to_text("temp.wav")
    emb = get_embedding(text)
    insert_doc(text, emb)
    return {"status":"indexed"}

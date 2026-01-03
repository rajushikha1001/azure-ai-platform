from fastapi import APIRouter
from app.services.openai_service import get_embedding, chat_llm
from app.services.search_service import search_vector

router = APIRouter()

@router.post("/chat")
async def chat(query: str):
    q_vec = get_embedding(query)
    docs = search_vector(q_vec)
    context = "\n".join(docs)

    prompt = f"""
    Answer ONLY using this company data:
    {context}

    Question: {query}
    """

    ans = chat_llm(prompt)
    return {"reply": ans}

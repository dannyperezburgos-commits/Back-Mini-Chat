# routers/rag_router.py
from fastapi import APIRouter, Form, UploadFile, File, HTTPException
from services import rag_service

router = APIRouter()

@router.post("/rag-chat")
async def rag_chat(message: str = Form(...),file: UploadFile = File(...)):

    contenido_binario = await file.read()
    if not contenido_binario:
        raise HTTPException(status_code=400, detail="El archivo está vacío.")

    texto_archivo = contenido_binario.decode("utf-8", errors="ignore")

    respuesta = rag_service.get_chat_response(
        mensaje=message,
        texto_archivo=texto_archivo,
        nombre_archivo=file.filename or "archivo"
    )

    return {
        "ok": True,
        "archivo": file.filename,
        "longitud_texto_usado": len(texto_archivo),
        "respuesta": respuesta
    }

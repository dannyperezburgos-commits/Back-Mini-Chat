# services/rag_service.py
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
)

Caracteres_Maximos = 12000 

def _preparar_contexto(texto: str) -> str:
    if not texto:
        return "SIN CONTENIDO"
    if len(texto) <= Caracteres_Maximos:
        return texto
    return texto[:Caracteres_Maximos] + "\n\n[... CONTENIDO RECORTADO POR LONGITUD ...]"

def get_chat_response(mensaje: str, texto_archivo: str, nombre_archivo: str = "archivo.txt") -> str:
    try:
        contexto = _preparar_contexto(texto_archivo)

        messages = [
            {
                "role": "system",
                "content": (
                    "Eres un asistente que SIEMPRE responde en español, "
                    "de forma clara, breve y enfocada. Si la respuesta no "
                    "está en el archivo, dilo explícitamente."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Contexto del archivo: {nombre_archivo}\n"
                    f"---\n{contexto}\n---\n\n"
                    f"Pregunta del usuario: {mensaje}\n\n"
                    "Usa solo el contenido del archivo como fuente principal. "
                    "Si debes inferir algo, indícalo como inferencia. "
                    "Si citas, hazlo con comillas breves."
                ),
            },
        ]

        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",  
            messages=messages,
            temperature=0.2,  
            max_tokens=800,   
        )
        return completion.choices[0].message.content

    except Exception as e:
        print(f"[rag_service] Error: {e}")
        return "Ocurrió un error al consultar el servicio de IA."

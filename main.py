from fastapi import FastAPI
from routers import rag_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.include_router(rag_router.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Puedes cambiar "*" por ["http://127.0.0.1:5500&quot;] si quieres más seguridad
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos los encabezados
)

@app.get("/")
async def index():
    return {"message": "Hello, World!"} 
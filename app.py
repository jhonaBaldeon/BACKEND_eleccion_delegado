import firebase_admin
from firebase_admin import credentials
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

# Inicializar Firebase
cred_path = os.environ.get("FIREBASE_CREDENTIALS_PATH", "serviceAccountKey.json")
cred = credentials.Certificate(cred_path)
firebase_admin.initialize_app(cred)

from src.apis.voto_router import router as votacion_router

app = FastAPI(title="API Elecciones Continental")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir router del voto
app.include_router(votacion_router)


@app.get("/")
def read_root():
    return {"status": "OK", "version": "2.0", "api": "Elecciones Continental"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "voting-api"}


# Para ejecutar localmente o en Render
if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

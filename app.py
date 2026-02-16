import firebase_admin
from firebase_admin import credentials
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import json

# Inicializar Firebase
try:
    # Opción 1: Leer desde variable de entorno (más seguro para Render)
    firebase_json = os.environ.get("FIREBASE_CREDENTIALS_JSON")

    if firebase_json:
        # Las credenciales vienen como string JSON en variable de entorno
        cred_dict = json.loads(firebase_json)
        cred = credentials.Certificate(cred_dict)
        print("✅ Firebase inicializado desde variable de entorno")
    else:
        # Opción 2: Leer desde archivo
        cred_path = os.environ.get(
            "FIREBASE_CREDENTIALS_PATH", "serviceAccountKey.json"
        )
        cred = credentials.Certificate(cred_path)
        print(f"✅ Firebase inicializado desde archivo: {cred_path}")

    firebase_admin.initialize_app(cred)
    firebase_initialized = True

except Exception as e:
    print(f"❌ Error al inicializar Firebase: {e}")
    firebase_initialized = False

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
    return {
        "status": "OK",
        "version": "2.0",
        "api": "Elecciones Continental",
        "firebase_initialized": firebase_initialized,
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy" if firebase_initialized else "error",
        "service": "voting-api",
        "firebase": "connected" if firebase_initialized else "disconnected",
    }


# Endpoint ultra-simple para keep-alive (responde inmediatamente, sin inicializar Firebase)
@app.get("/ping")
def ping():
    return {"status": "ok", "service": "elecciones-api"}


# Para ejecutar localmente o en Render
if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

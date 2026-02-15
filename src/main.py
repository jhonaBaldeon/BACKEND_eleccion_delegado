import firebase_admin
from firebase_admin import credentials
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import traceback

# 1. ESTO DEBE IR PRIMERO QUE NADA
try:
    cred = credentials.Certificate("serviceAccountKey.json")
    firebase_admin.initialize_app(cred)
    print("✅ Firebase inicializado correctamente")
except Exception as e:
    print(f"❌ Error al inicializar Firebase: {e}")
    traceback.print_exc()

# 2. AHORA RECIÉN IMPORTAMOS LO QUE USA FIREBASE
try:
    from src.apis.voto_router import router as votacion_router

    print("✅ Router importado correctamente")
except Exception as e:
    print(f"❌ Error al importar router: {e}")
    traceback.print_exc()
    from fastapi import APIRouter

    votacion_router = APIRouter()

app = FastAPI(title="API Elecciones Continental")

# Configurar CORS para permitir peticiones desde Flutter
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(votacion_router)


@app.get("/")
def read_root():
    return {
        "status": "Backend Funcionando",
        "version": "NUEVA_VERSION",
        "timestamp": "2025",
    }


@app.get("/test")
def test_endpoint():
    return {"message": "Este endpoint de prueba funciona correctamente"}


# Endpoint de debug para ver rutas
@app.get("/debug/routes")
def debug_routes():
    routes_list = []
    for route in app.routes:
        route_info = {"type": type(route).__name__}
        if hasattr(route, "path"):
            route_info["path"] = route.path
        if hasattr(route, "methods"):
            route_info["methods"] = list(route.methods) if route.methods else None
        routes_list.append(route_info)
    return {"total_routes": len(routes_list), "routes": routes_list}


# Endpoints de prueba directos
@app.get("/test/voto/verificar/{uid}")
def test_verificar(uid: str):
    return {"uid": uid, "hasVoted": False, "message": "Endpoint de prueba GET"}


@app.post("/test/voto/registrar")
def test_registrar():
    return {"message": "Endpoint de prueba POST"}

from fastapi import APIRouter, HTTPException
from src.schemas.voto_schema import VotoCreate, VotoResponse
from src.services.voto_service import VotoService

# Aquí definiste "router"
router = APIRouter(prefix="/voto", tags=["Votación"])
voto_service = VotoService()


@router.get("/verificar/{uid}")
async def verificar(uid: str):
    if voto_service.repository.existe_voto(uid):
        return {"hasVoted": True}
    return {"hasVoted": False}


# CAMBIO: Usa @router en lugar de @app_router
@router.post("/registrar", response_model=VotoResponse)
async def registrar(voto: VotoCreate):
    exito, mensaje = voto_service.procesar_voto(voto)
    if not exito:
        raise HTTPException(status_code=400, detail=mensaje)
    return {"message": mensaje}


# CAMBIO: Usa @router en lugar de @app_router
@router.delete("/limpiar")
async def limpiar():
    voto_service.limpiar_sistema()
    return {"message": "Base de datos reseteada"}


@router.get("/resultados")
async def resultados():
    """Obtiene los resultados de votación por candidato"""
    return voto_service.repository.obtener_resultados()

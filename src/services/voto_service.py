from src.repositories.voto_repository import VotoRepository
from src.schemas.voto_schema import VotoCreate

class VotoService:
    def __init__(self):
        self.repository = VotoRepository()

    def procesar_voto(self, voto: VotoCreate):
        if self.repository.existe_voto(voto.uid):
            return False, "El estudiante ya registró un voto previo."
        
        datos = {
            "candidateId": voto.candidateId,
            "userEmail": voto.userEmail
        }
        self.repository.guardar_voto(voto.uid, datos)
        return True, "Voto procesado correctamente."

    def limpiar_sistema(self):
        self.repository.eliminar_todos_los_votos()
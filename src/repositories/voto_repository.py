from firebase_admin import firestore


class VotoRepository:
    def __init__(self):
        self.db = firestore.client()
        self.collection = self.db.collection("votes")

    def existe_voto(self, uid: str):
        return self.collection.document(uid).get().exists

    def guardar_voto(self, uid: str, datos: dict):
        datos["votedAt"] = firestore.SERVER_TIMESTAMP
        self.collection.document(uid).set(datos)

    def eliminar_todos_los_votos(self):
        docs = self.collection.list_documents()
        for doc in docs:
            doc.delete()

    def obtener_resultados(self):
        """Cuenta los votos por candidato"""
        docs = self.collection.get()
        resultados = {}

        for doc in docs:
            data = doc.to_dict()
            candidate_id = data.get("candidateId")
            if candidate_id:
                resultados[candidate_id] = resultados.get(candidate_id, 0) + 1

        # Convertir a formato lista para la respuesta JSON
        return [{"candidateId": k, "votes": v} for k, v in resultados.items()]

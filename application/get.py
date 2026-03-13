from domain.ports import ConstruccionRepository


class ObtenerConstrucciones:

    def __init__(self, repository: ConstruccionRepository):
        self.repository = repository

    def ejecutar(self):
        return self.repository.obtener_construcciones()
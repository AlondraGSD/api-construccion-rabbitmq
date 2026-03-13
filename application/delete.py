from domain.ports import ConstruccionRepository


class EliminarConstruccion:

    def __init__(self, repository: ConstruccionRepository):
        self.repository = repository

    def ejecutar(self, id):
        return self.repository.eliminar_construccion(id)
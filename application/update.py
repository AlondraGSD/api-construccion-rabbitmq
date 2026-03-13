from domain.entities import Construccion
from domain.ports import ConstruccionRepository


class ActualizarConstruccion:

    def __init__(self, repository: ConstruccionRepository):
        self.repository = repository

    def ejecutar(self, id, obra, responsable, fechaInicio):

        construccion = Construccion(id, obra, responsable, fechaInicio)

        return self.repository.actualizar_construccion(construccion)
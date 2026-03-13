from domain.entities import Construccion

class CrearConstruccion:

    def __init__(self, repository):
        self.repository = repository

    def ejecutar(self, obra, responsable, fechaInicio):

        construccion = Construccion(
            None,
            obra,
            responsable,
            fechaInicio
        )

        return self.repository.crear_construccion(construccion)
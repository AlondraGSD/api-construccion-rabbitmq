from abc import ABC, abstractmethod
from .entities import Construccion


class ConstruccionRepository(ABC):

    @abstractmethod
    def crear_construccion(self, construccion: Construccion):
        pass

    @abstractmethod
    def obtener_construcciones(self):
        pass

    @abstractmethod
    def actualizar_construccion(self, construccion: Construccion):
        pass

    @abstractmethod
    def eliminar_construccion(self, id: int):
        pass
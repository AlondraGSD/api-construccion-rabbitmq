from fastapi import APIRouter
from infrastructure.adapters.api.schemas import ConstruccionSchema, ConstruccionCreate

from application.create import CrearConstruccion
from application.get import ObtenerConstrucciones
from application.update import ActualizarConstruccion
from application.delete import EliminarConstruccion

from infrastructure.adapters.database.mysql_repo import MySQLRepository
from infrastructure.adapters.rabbitmq.rabbit_publisher import enviar_mensaje

router = APIRouter()


def get_repository():
    return MySQLRepository()


@router.post("/construccion")
def crear_construccion(construccion: ConstruccionCreate):

    repo = get_repository()

    servicio = CrearConstruccion(repo)

    servicio.ejecutar(construccion.obra, construccion.responsable, construccion.fechaInicio)

    enviar_mensaje("Construccion creada")

    return {"mensaje": "Construccion creada"}


@router.get("/construccion")
def obtener_construcciones():

    repo = get_repository()

    servicio = ObtenerConstrucciones(repo)

    return servicio.ejecutar()


@router.put("/construccion")
def actualizar_construccion(construccion: ConstruccionSchema):

    repo = get_repository()

    servicio = ActualizarConstruccion(repo)

    servicio.ejecutar(
        construccion.id,
        construccion.obra,
        construccion.responsable,
        construccion.fechaInicio
    )

    enviar_mensaje("Construccion actualizada")

    return {"mensaje": "Construccion actualizada"}


@router.delete("/construccion/{id}")
def eliminar_construccion(id: int):

    repo = get_repository()

    servicio = EliminarConstruccion(repo)

    servicio.ejecutar(id)

    enviar_mensaje("Construccion eliminada")

    return {"mensaje": "Construccion eliminada"}
import mysql.connector
from domain.entities import Construccion
from infrastructure.config import MYSQL_HOST, MYSQL_DB, MYSQL_USER, MYSQL_PASSWORD, MYSQL_PORT


class MySQLRepository:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host=MYSQL_HOST,
            port=int(MYSQL_PORT),
            database=MYSQL_DB,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD
        )
        self.cursor = self.conn.cursor()

    def crear_construccion(self, construccion: Construccion):
        query = "INSERT INTO construccion (obra,responsable,fechaInicio) VALUES (%s,%s,%s)"
        self.cursor.execute(query, (construccion.obra, construccion.responsable, construccion.fechaInicio))
        self.conn.commit()

    def obtener_construcciones(self):
        self.cursor.execute("SELECT * FROM construccion")
        return self.cursor.fetchall()

    def actualizar_construccion(self, construccion: Construccion):
        query = "UPDATE construccion SET obra=%s,responsable=%s,fechaInicio=%s WHERE id=%s"
        self.cursor.execute(query, (construccion.obra, construccion.responsable, construccion.fechaInicio, construccion.id))
        self.conn.commit()

    def eliminar_construccion(self, id: int):
        self.cursor.execute("DELETE FROM construccion WHERE id=%s", (id,))
        self.conn.commit()
# prestamo.py
from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Prestamo:
    """
    Registro de un préstamo de libro a un usuario.
    Nombres EXACTOS de campos (no cambiar):
      - id_usuario
      - nombre_usuario
      - id_libro
      - titulo_libro
      - fecha_prestamo
      - fecha_devolucion (puede ser None)
    """
    id_usuario: str
    nombre_usuario: str
    id_libro: str
    titulo_libro: str
    fecha_prestamo: date
    fecha_devolucion: Optional[date]  # None si no hay fecha registrada


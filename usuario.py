from dataclasses import dataclass

@dataclass(frozen=True)
class Usuario:
    #Datos de usurio
    id_usuario: str
    nombre: str
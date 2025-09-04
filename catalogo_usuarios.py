from usuario import Usuario
from validador_lexico import validar_id_usuario, validar_nombre_usuario

class CatalogoUsuarios:
    """Maneja el catálogo de usuarios en memoria (diccionario: id -> Usuario)."""

    def __init__(self):
        self.usuarios: dict[str, Usuario] = {}

    def cargar_desde_archivo(self, ruta_archivo: str) -> None:
        """Lee archivo 'id;nombre' y guarda usuarios válidos en memoria."""
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                for num_linea, linea in enumerate(archivo, start=1):
                    linea = linea.strip()
                    if not linea:
                        continue

                    partes = linea.split(";")
                    if len(partes) != 2:
                        print(f"[Error] Línea {num_linea}: se esperaban 2 campos (id;nombre)")
                        continue

                    id_texto, nombre_texto = partes
                    id_valido = validar_id_usuario(id_texto, num_linea)
                    nombre_valido = validar_nombre_usuario(nombre_texto, num_linea)

                    if id_valido and nombre_valido:
                        self.usuarios[id_valido] = Usuario(id_valido, nombre_valido)

            print(f"[OK] Usuarios cargados: {len(self.usuarios)}")

        except FileNotFoundError:
            print(f"[Error] No se encontró el archivo {ruta_archivo}")

    def obtener_usuario(self, id_usuario: str) -> Usuario | None:
        return self.usuarios.get(id_usuario)

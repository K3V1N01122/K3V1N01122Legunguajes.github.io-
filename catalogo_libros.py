from libro import Libro
from validador_lexico import validar_id_libro, validar_titulo_libro

class CatalogoLibros:
    """Maneja el catálogo de libros en memoria (diccionario: id -> Libro)."""

    def __init__(self):
        self.libros: dict[str, Libro] = {}

    def cargar_desde_archivo(self, ruta_archivo: str) -> None:
        """Lee archivo 'id;titulo' y guarda libros válidos en memoria."""
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                for num_linea, linea in enumerate(archivo, start=1):  # <- start=1
                    linea = linea.strip()
                    if not linea:
                        continue

                    partes = linea.split(";")
                    if len(partes) != 2:
                        print(f"[Error] Línea {num_linea}: se esperaban 2 campos (id;titulo)")
                        continue

                    id_texto, titulo_texto = partes
                    id_valido = validar_id_libro(id_texto, num_linea)
                    titulo_valido = validar_titulo_libro(titulo_texto, num_linea)

                    if id_valido and titulo_valido:
                        # Usamos argumentos con nombre para evitar errores por orden/typos
                        self.libros[id_valido] = Libro(id_libro=id_valido, titulo=titulo_valido)

            print(f"[OK] Libros cargados: {len(self.libros)}")

        except FileNotFoundError:
            print(f"[Error] No se encontró el archivo {ruta_archivo}")

    def obtener_libro(self, id_libro: str) -> Libro | None:
        return self.libros.get(id_libro)

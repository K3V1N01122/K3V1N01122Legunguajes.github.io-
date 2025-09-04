# registro_prestamos.py
from prestamo import Prestamo
from validador_lexico import (
    validar_id_usuario,
    validar_nombre_usuario,
    validar_id_libro,
    validar_titulo_libro,
    convertir_a_fecha,    # usamos esta función para fechas
)

class RegistroPrestamos:
    """Lee el archivo .lfa y guarda préstamos válidos en memoria (lista)."""

    def __init__(self):
        self.prestamos: list[Prestamo] = []

    def cargar_desde_archivo(self, ruta_archivo: str, catalogo_usuarios, catalogo_libros) -> None:
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                for num_linea, linea in enumerate(archivo, start=1):
                    linea = linea.strip()
                    if not linea or linea.startswith("#"):
                        continue  # ignora líneas vacías o comentarios

                    partes = linea.split(";")
                    # Se esperan 6 campos: id_usuario;nombre_usuario;id_libro;titulo_libro;fecha_prestamo;fecha_devolucion
                    if len(partes) < 5:
                        print(f"[Error] Línea {num_linea}: se esperaban 6 campos (el último puede venir vacío)")
                        continue
                    while len(partes) < 6:
                        partes.append("")

                    id_u_txt, nom_txt, id_l_txt, tit_txt, f_p_txt, f_d_txt = partes

                    # 1) Validación léxica básica de cada campo
                    id_valido = validar_id_usuario(id_u_txt, num_linea)
                    nom_valido = validar_nombre_usuario(nom_txt, num_linea)
                    id_libro_valido = validar_id_libro(id_l_txt, num_linea)
                    titulo_valido = validar_titulo_libro(tit_txt, num_linea)
                    fecha_prestamo_valida = convertir_a_fecha(f_p_txt, num_linea, "fecha_prestamo", permitir_vacio=False)
                    fecha_devolucion_valida = convertir_a_fecha(f_d_txt, num_linea, "fecha_devolucion", permitir_vacio=True)

                    if not (id_valido and nom_valido and id_libro_valido and titulo_valido and fecha_prestamo_valida):
                        # si algún campo obligatorio falla, saltamos la línea
                        continue

                    # 2) Validación de existencia en catálogos
                    if id_valido not in catalogo_usuarios.usuarios:
                        print(f"[Error] Línea {num_linea}: usuario '{id_valido}' no existe en catálogo")
                        continue
                    if id_libro_valido not in catalogo_libros.libros:
                        print(f"[Error] Línea {num_linea}: libro '{id_libro_valido}' no existe en catálogo")
                        continue

                    # 3) Usar SIEMPRE los nombres/títulos oficiales de los catálogos
                    nombre_oficial = catalogo_usuarios.usuarios[id_valido].nombre
                    titulo_oficial = catalogo_libros.libros[id_libro_valido].titulo

                    # 4) CREAR el objeto Prestamo con NOMBRES EXACTOS de campos
                    prestamo = Prestamo(
                        id_usuario=id_valido,
                        nombre_usuario=nombre_oficial,
                        id_libro=id_libro_valido,
                        titulo_libro=titulo_oficial,
                        fecha_prestamo=fecha_prestamo_valida,
                        fecha_devolucion=fecha_devolucion_valida
                    )

                    # 5) Guardar en memoria
                    self.prestamos.append(prestamo)

            print(f"[OK] Préstamos cargados: {len(self.prestamos)}")

        except FileNotFoundError:
            print(f"[Error] No se encontró el archivo {ruta_archivo}")

    def obtener_prestamos(self) -> list[Prestamo]:
        return self.prestamos
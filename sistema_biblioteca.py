from datetime import date
from catalogo_usuarios import CatalogoUsuarios
from catalogo_libros import CatalogoLibros
from registro_prestamos import RegistroPrestamos

class SistemaBiblioteca:
    """Une usuarios, libros y préstamos; genera reportes en consola."""

    def __init__(self):
        self.catalogo_usuarios = CatalogoUsuarios()
        self.catalogo_libros = CatalogoLibros()
        self.registro_prestamos = RegistroPrestamos()

    # ---- Cargas ----
    def cargar_usuarios(self, ruta: str) -> None:
        self.catalogo_usuarios.cargar_desde_archivo(ruta)

    def cargar_libros(self, ruta: str) -> None:
        self.catalogo_libros.cargar_desde_archivo(ruta)

    def cargar_prestamos(self, ruta: str) -> None:
        if not self.catalogo_usuarios.usuarios or not self.catalogo_libros.libros:
            print("[Aviso] Cargue primero usuarios y libros para validar los códigos.")
        self.registro_prestamos.cargar_desde_archivo(ruta, self.catalogo_usuarios, self.catalogo_libros)

    # ---- Reportes consola ----
    def mostrar_historial(self) -> None:
        lista = self.registro_prestamos.prestamos
        if not lista:
            print("[Sin datos] No hay préstamos cargados.")
            return
        print("\n=== Historial de Préstamos ===")
        print("id_usuario | nombre_usuario | id_libro | titulo_libro | fecha_prestamo | fecha_devolucion")
        for p in lista:
            fd = p.fecha_devolucion.isoformat() if p.fecha_devolucion else ""
            print(f"{p.id_usuario} | {p.nombre_usuario} | {p.id_libro} | {p.titulo_libro} | {p.fecha_prestamo.isoformat()} | {fd}")

    def mostrar_usuarios_unicos(self) -> None:
        vistos = set()
        salida = []
        for p in self.registro_prestamos.prestamos:
            if p.id_usuario not in vistos:
                vistos.add(p.id_usuario)
                nombre = self.catalogo_usuarios.usuarios[p.id_usuario].nombre
                salida.append((p.id_usuario, nombre))
        print("\n=== Usuarios con préstamos (únicos) ===")
        print("id_usuario | nombre_usuario")
        for uid, nombre in salida:
            print(f"{uid} | {nombre}")
        print(f"Total usuarios únicos: {len(salida)}")

    def mostrar_libros_prestados(self) -> None:
        vistos = set()
        salida = []
        for p in self.registro_prestamos.prestamos:
            if p.id_libro not in vistos:
                vistos.add(p.id_libro)
                titulo = self.catalogo_libros.libros[p.id_libro].titulo
                salida.append((p.id_libro, titulo))
        print("\n=== Libros prestados (únicos) ===")
        print("id_libro | titulo_libro")
        for lid, titulo in salida:
            print(f"{lid} | {titulo}")
        print(f"Total libros distintos prestados: {len(salida)}")

    def mostrar_estadisticas(self) -> None:
        lista = self.registro_prestamos.prestamos
        total = len(lista)
        conteo_por_libro: dict[str, int] = {}
        conteo_por_usuario: dict[str, int] = {}
        for p in lista:
            conteo_por_libro[p.id_libro] = conteo_por_libro.get(p.id_libro, 0) + 1
            conteo_por_usuario[p.id_usuario] = conteo_por_usuario.get(p.id_usuario, 0) + 1
        id_libro_top = max(conteo_por_libro, key=conteo_por_libro.get) if conteo_por_libro else None
        id_usuario_top = max(conteo_por_usuario, key=conteo_por_usuario.get) if conteo_por_usuario else None
        libro_top = self.catalogo_libros.libros[id_libro_top].titulo if id_libro_top else "—"
        usuario_top = self.catalogo_usuarios.usuarios[id_usuario_top].nombre if id_usuario_top else "—"
        print("\n=== Estadísticas de Préstamos ===")
        print(f"Total de préstamos: {total}")
        print(f"Libro más prestado: {libro_top}")
        print(f"Usuario más activo: {usuario_top}")
        print(f"Total de usuarios únicos: {len(conteo_por_usuario)}")

    def mostrar_prestamos_vencidos(self) -> None:
        hoy = date.today()
        vencidos = [p for p in self.registro_prestamos.prestamos if p.fecha_devolucion and p.fecha_devolucion < hoy]
        print("\n=== Préstamos vencidos (fecha_devolucion < hoy) ===")
        if not vencidos:
            print("(Ninguno)")
            return
        print("id_usuario | nombre_usuario | id_libro | titulo_libro | fecha_prestamo | fecha_devolucion")
        for p in vencidos:
            print(f"{p.id_usuario} | {p.nombre_usuario} | {p.id_libro} | {p.titulo_libro} | {p.fecha_prestamo.isoformat()} | {p.fecha_devolucion.isoformat()}")
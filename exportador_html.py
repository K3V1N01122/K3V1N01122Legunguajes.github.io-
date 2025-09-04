from datetime import datetime, date

class ExportadorHTML:
    """Genera los 5 reportes HTML y un índice con enlaces."""

    def __init__(self, sistema_biblioteca):
        self.sistema = sistema_biblioteca

    def exportar_todos(self, carpeta: str = "reportes") -> None:
        import os
        os.makedirs(carpeta, exist_ok=True)
        rutas = []
        rutas.append(self._crear_html_historial(f"{carpeta}/historial.html"))
        rutas.append(self._crear_html_usuarios(f"{carpeta}/usuarios.html"))
        rutas.append(self._crear_html_libros(f"{carpeta}/libros.html"))
        rutas.append(self._crear_html_estadisticas(f"{carpeta}/estadisticas.html"))
        rutas.append(self._crear_html_vencidos(f"{carpeta}/vencidos.html"))
        self._crear_html_index(f"{carpeta}/index.html")
        print("\n[OK] Reportes exportados en:")
        for r in rutas:
            print(" -", r)
        print(" -", f"{carpeta}/index.html")

    def _plantilla(self, titulo: str, cuerpo_html: str) -> str:
        return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{titulo}</title>
<style>
body{{font-family:Arial, sans-serif; margin:24px}}
table{{border-collapse:collapse; width:100%}}
th,td{{border:1px solid #ccc; padding:8px; text-align:left}}
thead tr{{background:#f4f4f4}}
.small{{color:#666; font-size:12px}}
a{{color:#0a58ca; text-decoration:none}}
</style>
</head>
<body>
<nav class="small"><a href="index.html">Inicio</a></nav>
<h1>{titulo}</h1>
{cuerpo_html}
<p class="small">Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
</body>
</html>"""

    def _crear_html_historial(self, ruta: str) -> str:
        filas = []
        for p in self.sistema.registro_prestamos.prestamos:
            fd = p.fecha_devolucion.isoformat() if p.fecha_devolucion else ""
            filas.append(f"<tr><td>{p.id_usuario}</td><td>{p.nombre_usuario}</td><td>{p.id_libro}</td><td>{p.titulo_libro}</td><td>{p.fecha_prestamo.isoformat()}</td><td>{fd}</td></tr>")
        cuerpo = """
<table>
<thead><tr><th>id_usuario</th><th>nombre_usuario</th><th>id_libro</th><th>titulo_libro</th><th>fecha_prestamo</th><th>fecha_devolucion</th></tr></thead>
<tbody>
""" + "\n".join(filas) + "\n</tbody>\n</table>"
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self._plantilla("Historial de Préstamos", cuerpo))
        return ruta

    def _crear_html_usuarios(self, ruta: str) -> str:
        vistos = set()
        filas = []
        for p in self.sistema.registro_prestamos.prestamos:
            if p.id_usuario not in vistos:
                vistos.add(p.id_usuario)
                nombre = self.sistema.catalogo_usuarios.usuarios[p.id_usuario].nombre
                filas.append(f"<tr><td>{p.id_usuario}</td><td>{nombre}</td></tr>")
        cuerpo = f"""
<table>
<thead><tr><th>id_usuario</th><th>nombre_usuario</th></tr></thead>
<tbody>
{chr(10).join(filas)}
</tbody>
<tfoot><tr><td colspan="2">Total usuarios únicos: {len(vistos)}</td></tr></tfoot>
</table>"""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self._plantilla("Usuarios con Préstamos (Únicos)", cuerpo))
        return ruta

    def _crear_html_libros(self, ruta: str) -> str:
        vistos = set()
        filas = []
        for p in self.sistema.registro_prestamos.prestamos:
            if p.id_libro not in vistos:
                vistos.add(p.id_libro)
                titulo = self.sistema.catalogo_libros.libros[p.id_libro].titulo
                filas.append(f"<tr><td>{p.id_libro}</td><td>{titulo}</td></tr>")
        cuerpo = f"""
<table>
<thead><tr><th>id_libro</th><th>titulo_libro</th></tr></thead>
<tbody>
{chr(10).join(filas)}
</tbody>
<tfoot><tr><td colspan="2">Total libros distintos prestados: {len(vistos)}</td></tr></tfoot>
</table>"""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self._plantilla("Libros Prestados (Únicos)", cuerpo))
        return ruta

    def _crear_html_estadisticas(self, ruta: str) -> str:
        lista = self.sistema.registro_prestamos.prestamos
        total = len(lista)
        por_libro, por_usuario = {}, {}
        for p in lista:
            por_libro[p.id_libro] = por_libro.get(p.id_libro, 0) + 1
            por_usuario[p.id_usuario] = por_usuario.get(p.id_usuario, 0) + 1
        id_libro_top = max(por_libro, key=por_libro.get) if por_libro else None
        id_usuario_top = max(por_usuario, key=por_usuario.get) if por_usuario else None
        libro_top = self.sistema.catalogo_libros.libros[id_libro_top].titulo if id_libro_top else "—"
        usuario_top = self.sistema.catalogo_usuarios.usuarios[id_usuario_top].nombre if id_usuario_top else "—"
        cuerpo = f"""
<table>
<tbody>
<tr><td>Total de préstamos</td><td>{total}</td></tr>
<tr><td>Libro más prestado</td><td>{libro_top}</td></tr>
<tr><td>Usuario más activo</td><td>{usuario_top}</td></tr>
<tr><td>Total de usuarios únicos</td><td>{len(por_usuario)}</td></tr>
</tbody>
</table>"""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self._plantilla("Estadísticas de Préstamos", cuerpo))
        return ruta

    def _crear_html_vencidos(self, ruta: str) -> str:
        hoy = date.today()
        filas = []
        for p in self.sistema.registro_prestamos.prestamos:
            if p.fecha_devolucion and p.fecha_devolucion < hoy:
                filas.append(f"<tr><td>{p.id_usuario}</td><td>{p.nombre_usuario}</td><td>{p.id_libro}</td><td>{p.titulo_libro}</td><td>{p.fecha_prestamo.isoformat()}</td><td>{p.fecha_devolucion.isoformat()}</td></tr>")
        filas_html = "<tr><td colspan='6'>(Ninguno)</td></tr>" if not filas else "\n".join(filas)
        cuerpo = f"""
<table>
<thead><tr><th>id_usuario</th><th>nombre_usuario</th><th>id_libro</th><th>titulo_libro</th><th>fecha_prestamo</th><th>fecha_devolucion</th></tr></thead>
<tbody>
{filas_html}
</tbody>
</table>"""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self._plantilla("Préstamos Vencidos", cuerpo))
        return ruta

    def _crear_html_index(self, ruta: str) -> None:
        links = """
<ul>
  <li><a href="historial.html">Historial de Préstamos</a></li>
  <li><a href="usuarios.html">Usuarios (Únicos)</a></li>
  <li><a href="libros.html">Libros Prestados (Únicos)</a></li>
  <li><a href="estadisticas.html">Estadísticas</a></li>
  <li><a href="vencidos.html">Préstamos Vencidos</a></li>
</ul>"""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self._plantilla("Reportes – Biblioteca Digital", links))

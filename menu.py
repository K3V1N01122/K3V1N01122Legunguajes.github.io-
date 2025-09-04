from sistema_biblioteca import SistemaBiblioteca
from exportador_html import ExportadorHTML

def mostrar_menu():
    sistema = SistemaBiblioteca()
    exportador = ExportadorHTML(sistema)

    while True:
        print("\n=========== MENÚ PRINCIPAL ===========")
        print("1) Cargar usuarios")
        print("2) Cargar libros")
        print("3) Cargar préstamos (.lfa)")
        print("4) Mostrar historial de préstamos")
        print("5) Mostrar usuarios únicos")
        print("6) Mostrar libros prestados")
        print("7) Mostrar estadísticas")
        print("8) Mostrar préstamos vencidos")
        print("9) Exportar todos los reportes a HTML")
        print("0) Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ruta = input("Ruta de archivo de usuarios: ").strip()
            sistema.cargar_usuarios(ruta)
        elif opcion == "2":
            ruta = input("Ruta de archivo de libros: ").strip()
            sistema.cargar_libros(ruta)
        elif opcion == "3":
            ruta = input("Ruta de archivo de préstamos (.lfa): ").strip()
            sistema.cargar_prestamos(ruta)
        elif opcion == "4":
            sistema.mostrar_historial()
        elif opcion == "5":
            sistema.mostrar_usuarios_unicos()
        elif opcion == "6":
            sistema.mostrar_libros_prestados()
        elif opcion == "7":
            sistema.mostrar_estadisticas()
        elif opcion == "8":
            sistema.mostrar_prestamos_vencidos()
        elif opcion == "9":
            carpeta = input("Carpeta destino (default 'reportes'): ").strip() or "reportes"
            exportador.exportar_todos(carpeta)
        elif opcion == "0":
            print("Hasta pronto.")
            break
        else:
            print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    mostrar_menu()

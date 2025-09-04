from datetime import datetime, date
from typing import Optional

# Alfabetos permitidos (solo funciones nativas, sin regex ni librerías externas)
LETRAS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚáéíóúÑñ"
DIGITOS = "0123456789"
ESPACIO = " "
PUNTOS_TITULO = ".,:;-'()&/"

def _error_lexico(num_linea: int, posicion: int, caracter: str, campo: str) -> None:
    print(f"[Error léxico] Línea {num_linea}, pos {posicion}, campo '{campo}': carácter inválido '{caracter}'")

def _validar_caracteres(texto: str, permitidos: str, num_linea: int, campo: str) -> bool:
    for i, ch in enumerate(texto, start=1):
        if ch not in permitidos:
            _error_lexico(num_linea, i, ch, campo)
            return False
    return True

def validar_id_usuario(texto: str, num_linea: int) -> Optional[str]:
    s = texto.strip()
    if not s:
        print(f"[Error] Línea {num_linea}: id_usuario vacío")
        return None
    return s if _validar_caracteres(s, DIGITOS, num_linea, "id_usuario") else None

def validar_nombre_usuario(texto: str, num_linea: int) -> Optional[str]:
    s = texto.strip()
    if not s:
        print(f"[Error] Línea {num_linea}: nombre_usuario vacío")
        return None
    permitidos = LETRAS + ESPACIO
    return s if _validar_caracteres(s, permitidos, num_linea, "nombre_usuario") else None

def validar_id_libro(texto: str, num_linea: int) -> Optional[str]:
    s = texto.strip()
    if not s:
        print(f"[Error] Línea {num_linea}: id_libro vacío")
        return None
    permitidos = LETRAS + DIGITOS + "-"
    return s if _validar_caracteres(s, permitidos, num_linea, "id_libro") else None

def validar_titulo_libro(texto: str, num_linea: int) -> Optional[str]:
    s = texto.strip()
    if not s:
        print(f"[Error] Línea {num_linea}: titulo_libro vacío")
        return None
    permitidos = LETRAS + DIGITOS + ESPACIO + PUNTOS_TITULO
    return s if _validar_caracteres(s, permitidos, num_linea, "titulo_libro") else None

def _patron_fecha_valido(s: str) -> bool:
    # Valida patrón simple YYYY-MM-DD sin regex
    if len(s) != 10:
        return False
    for i, ch in enumerate(s):
        if i in (4, 7):
            if ch != "-":
                return False
        else:
            if ch not in DIGITOS:
                return False
    return True

def convertir_a_fecha(texto: str, num_linea: int, campo: str, permitir_vacio: bool = False) -> Optional[date]:
    """Convierte 'YYYY-MM-DD' a date. Si permitir_vacio=True y viene vacío, retorna None."""
    s = texto.strip()
    if not s:
        if permitir_vacio:
            return None
        print(f"[Error] Línea {num_linea}: {campo} vacío")
        return None

    if not _patron_fecha_valido(s):
        # reporta el primer carácter inválido
        for pos, ch in enumerate(s, start=1):  # <- start=1 (corregido)
            es_guion_ok = (pos in (5, 8) and ch == "-")
            es_digito_ok = (pos not in (5, 8) and ch in DIGITOS)
            if not (es_guion_ok or es_digito_ok):
                _error_lexico(num_linea, pos, ch, campo)
                break
        return None

    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        print(f"[Error] Línea {num_linea}: {campo} no es una fecha válida ('{s}')")
        return None

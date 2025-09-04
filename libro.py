from dataclasses import dataclass

@dataclass(frozen=True)
class Libro:
    """Representa un libro del catálogo."""
    id_libro: str
    titulo: str
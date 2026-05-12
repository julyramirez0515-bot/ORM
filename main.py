from database import engine, SessionLocal
from models import Base
from crud import *

from datetime import date


# Crear tablas
Base.metadata.create_all(bind=engine)

# Crear sesión
session = SessionLocal()


# =========================
# INSERTAR AUTORES
# =========================
autor1 = crear_autor(
    session,
    "Gabriel García Márquez",
    "Colombiana"
)

autor2 = crear_autor(
    session,
    "Julio Verne",
    "Francesa"
)


# =========================
# INSERTAR LIBROS
# =========================
libro1 = crear_libro(
    session,
    "Cien años de soledad",
    "Novela",
    1967,
    autor1.id
)

libro2 = crear_libro(
    session,
    "Viaje al centro de la tierra",
    "Ciencia ficción",
    1864,
    autor2.id
)


# =========================
# INSERTAR USUARIOS
# =========================
usuario1 = crear_usuario(
    session,
    "Carlos Pérez",
    "carlos@email.com",
    "3001112233"
)


# =========================
# REGISTRAR PRESTAMO
# =========================
prestamo1 = registrar_prestamo(
    session,
    libro1.id,
    usuario1.id,
    date(2026, 5, 30)
)

print("DATOS INSERTADOS CORRECTAMENTE")

# ==================================
# BUSQUEDA POR TITULO
# ==================================

print("\n===== BUSQUEDA POR TITULO =====")

resultado = buscar_por_titulo(
    session,
    "Cien"
)

for libro in resultado:

    print(libro.titulo)


# ==================================
# BUSQUEDA POR AUTOR
# ==================================

print("\n===== BUSQUEDA POR AUTOR =====")

resultado = buscar_por_autor(
    session,
    "Julio"
)

for libro in resultado:

    print(libro.titulo)


# ==================================
# BUSQUEDA POR GENERO
# ==================================

print("\n===== BUSQUEDA POR GENERO =====")

resultado = buscar_por_genero(
    session,
    "Novela"
)

for libro in resultado:

    print(libro.titulo)


# ==================================
# LISTAR PRESTAMOS
# ==================================

print("\n===== PRESTAMOS =====")

prestamos = listar_prestamos(session)

for p in prestamos:

    print(
        f"Libro: {p.libro.titulo} | Usuario: {p.usuario.nombre}"
    )


# ==================================
# ACTUALIZAR LIBRO
# ==================================

print("\n===== ACTUALIZAR LIBRO =====")

actualizar_libro(
    session,
    1,
    "Cien años de soledad - Edición Especial"
)

print("Libro actualizado")


# ==================================
# ELIMINAR LIBRO
# ==================================

print("\n===== ELIMINAR LIBRO =====")

mensaje = eliminar_libro(
    session,
    2
)

print(mensaje)
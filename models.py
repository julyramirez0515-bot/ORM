from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from database import Base


# =========================
# TABLA AUTORES
# =========================
class Autor(Base):

    __tablename__ = "autores"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    nacionalidad = Column(String)

    libros = relationship("Libro", back_populates="autor")


# =========================
# TABLA LIBROS
# =========================
class Libro(Base):

    __tablename__ = "libros"

    id = Column(Integer, primary_key=True)
    titulo = Column(String, nullable=False)
    genero = Column(String)
    anio_publicacion = Column(Integer)

    autor_id = Column(Integer, ForeignKey("autores.id"))

    autor = relationship("Autor", back_populates="libros")

    prestamos = relationship(
        "Prestamo",
        back_populates="libro"
    )


# =========================
# TABLA USUARIOS
# =========================
class Usuario(Base):

    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True)
    telefono = Column(String)

    prestamos = relationship(
        "Prestamo",
        back_populates="usuario"
    )


# =========================
# TABLA PRESTAMOS
# =========================
class Prestamo(Base):

    __tablename__ = "prestamos"

    id = Column(Integer, primary_key=True)

    libro_id = Column(
        Integer,
        ForeignKey("libros.id")
    )

    usuario_id = Column(
        Integer,
        ForeignKey("usuarios.id")
    )

    fecha_prestamo = Column(Date)
    fecha_devolucion = Column(Date)

    libro = relationship(
        "Libro",
        back_populates="prestamos"
    )

    usuario = relationship(
        "Usuario",
        back_populates="prestamos"
    )
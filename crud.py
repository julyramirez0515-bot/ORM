from sqlalchemy.orm import Session
from models import Autor, Libro, Usuario, Prestamo
from datetime import date


# =========================
# CREAR AUTOR
# =========================
def crear_autor(
    db: Session,
    nombre: str,
    nacionalidad: str
):

    autor = Autor(
        nombre=nombre,
        nacionalidad=nacionalidad
    )

    db.add(autor)

    db.commit()

    db.refresh(autor)

    return autor


# =========================
# CREAR LIBRO
# =========================
def crear_libro(
    db: Session,
    titulo: str,
    genero: str,
    anio_publicacion: int,
    autor_id: int
):

    libro = Libro(
        titulo=titulo,
        genero=genero,
        anio_publicacion=anio_publicacion,
        autor_id=autor_id
    )

    db.add(libro)

    db.commit()

    db.refresh(libro)

    return libro


# =========================
# CREAR USUARIO
# =========================
def crear_usuario(
    db: Session,
    nombre: str,
    email: str,
    telefono: str
):

    usuario = Usuario(
        nombre=nombre,
        email=email,
        telefono=telefono
    )

    db.add(usuario)

    db.commit()

    db.refresh(usuario)

    return usuario


# =========================
# REGISTRAR PRESTAMO
# =========================
def registrar_prestamo(
    db: Session,
    libro_id: int,
    usuario_id: int,
    fecha_devolucion: date
):

    prestamo = Prestamo(
        libro_id=libro_id,
        usuario_id=usuario_id,
        fecha_prestamo=date.today(),
        fecha_devolucion=fecha_devolucion
    )

    db.add(prestamo)

    db.commit()

    db.refresh(prestamo)

    return prestamo
# =========================
# BUSCAR LIBRO POR TITULO
# =========================
def buscar_por_titulo(
    db: Session,
    texto: str
):

    return db.query(Libro).filter(
        Libro.titulo.like(f"%{texto}%")
    ).all()


# =========================
# BUSCAR POR GENERO
# =========================
def buscar_por_genero(
    db: Session,
    genero: str
):

    return db.query(Libro).filter(
        Libro.genero == genero
    ).all()


# =========================
# BUSCAR POR AUTOR
# =========================
def buscar_por_autor(
    db: Session,
    nombre_autor: str
):

    return db.query(Libro).join(Autor).filter(
        Autor.nombre.like(f"%{nombre_autor}%")
    ).all()


# =========================
# LISTAR PRESTAMOS
# =========================
def listar_prestamos(db: Session):

    return db.query(Prestamo).all()


# =========================
# ACTUALIZAR LIBRO
# =========================
def actualizar_libro(
    db: Session,
    libro_id: int,
    nuevo_titulo: str
):

    libro = db.query(Libro).filter(
        Libro.id == libro_id
    ).first()

    if libro:

        libro.titulo = nuevo_titulo

        db.commit()

        return libro

    return None


# =========================
# ELIMINAR LIBRO
# =========================
def eliminar_libro(
    db: Session,
    libro_id: int
):

    libro = db.query(Libro).filter(
        Libro.id == libro_id
    ).first()

    if libro:

        db.delete(libro)

        db.commit()

        return "Libro eliminado"

    return "Libro no encontrado"
from sqlalchemy import func
from datetime import date


# =========================
# AUTOR CON MAS LIBROS
# =========================
def autor_con_mas_libros(db: Session):

    resultado = db.query(
        Autor.nombre,
        func.count(Libro.id).label("cantidad")
    ).join(Libro).group_by(
        Autor.id
    ).order_by(
        func.count(Libro.id).desc()
    ).first()

    return resultado


# =========================
# PRESTAMOS VENCIDOS
# =========================
def prestamos_vencidos(db: Session):

    return db.query(Prestamo).filter(
        Prestamo.fecha_devolucion < date.today()
    ).all()
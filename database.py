from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Ruta de la base de datos SQLite
DATABASE_URL = "sqlite:///biblioteca.db"

# Crear conexión
engine = create_engine(DATABASE_URL, echo=True)

# Crear sesiones
SessionLocal = sessionmaker(bind=engine)

# Clase base para modelos
Base = declarative_base()
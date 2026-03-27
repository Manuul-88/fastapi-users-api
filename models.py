from sqlalchemy import Column, Integer, String
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False, index=True)
    correo = Column(String(120), nullable=False, unique=True, index=True)
    edad = Column(Integer, nullable=False)
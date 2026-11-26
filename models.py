
from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base


class Tutor(Base):
    __tablename__ = "tutores"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    telefone = Column(String(20), nullable=False)


class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    especie = Column(String(50), nullable=False)
    tutorId = Column(Integer, ForeignKey("tutores.id"))

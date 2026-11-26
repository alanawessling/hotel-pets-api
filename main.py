
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, Base, get_db
import models
import schemas


Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Hotel Pets")


# LISTAR TODOS OS TUTORES
@app.get("/tutores", response_model=list[schemas.TutorResponse])
def listartutores(db: Session = Depends(get_db)):
    tutores = db.query(models.Tutor).all()
    return tutores


# LISTAR TODOS OS PETS
@app.get("/pets", response_model=list[schemas.PetResponse])
def listarpets(db: Session = Depends(get_db)):
    pets = db.query(models.Pet).all()
    return pets


# CONSULTAR TUTOR POR ID
@app.get("/tutores/{id}", response_model=schemas.TutorResponse)
def consultartutor(id: int, db: Session = Depends(get_db)):
    tutor = db.query(models.Tutor).filter(
        models.Tutor.id == id
    ).first()

    if tutor is None:
        raise HTTPException(
            status_code=404,
            detail="Tutor não encontrado"
        )

    return tutor


# CONSULTAR PET POR ID
@app.get("/pets/{id}", response_model=schemas.PetResponse)
def consultarpet(id: int, db: Session = Depends(get_db)):
    pet = db.query(models.Pet).filter(
        models.Pet.id == id
    ).first()

    if pet is None:
        raise HTTPException(
            status_code=404,
            detail="Pet não encontrado"
        )

    return pet

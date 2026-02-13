from fastapi import Depends, FastAPI, HTTPException, APIRouter
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import models, schemas

router = APIRouter(prefix="/students", tags=["Students"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.StudentResponse)
def add_student(std:schemas.StudentCreate, db: Session = Depends(get_db)):
    new_std = models.Student(name=std.name, age=std.age, course=std.course)
    db.add(new_std)
    db.commit()
    db.refresh(new_std)
    return new_std

@router.get("/", response_model=list[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    return students

@router.get("/{std_id}", response_model=schemas.StudentResponse)
def get_student_by_id(std_id:int, db:Session = Depends(get_db)):
    std = db.query(models.Student).filter(models.Student.id == std_id).first()
    if not std:
        raise HTTPException(status_code=404, detail="Student not found!")
    return std

@router.put("{std_id}", response_model=schemas.StudentResponse)
def update_student(std_id:int, std:schemas.StudentCreate, db:Session = Depends(get_db)):
    existing_std = db.query(models.Student).filter(models.Student.id == std_id).first()
    if not existing_std:
        raise HTTPException(status_code=404, detail="Student not found!")
    for key, value in std.model_dump().items():
        setattr(existing_std, key, value)
    db.commit()
    db.refresh(existing_std)
    return {"message":"Student updated successfully!","student": existing_std}

@router.delete("/{std_id}")
def delete_student(std_id:int, db:Session = Depends(get_db)):
    std = db.query(models.Student).filter(models.Student.id == std_id).first()
    if not std:
        raise HTTPException(status_code=404, detail="Student not found!")
    db.delete(std)
    db.commit()
    return {"message":"Student deleted successfully!"}


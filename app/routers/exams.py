from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/exams", tags=["exams"])

@router.get("/", response_model=list[schemas.ExamOut])
def list_exams(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    return crud.get_all(db, models.Exam, skip, limit)

@router.post("/", response_model=schemas.ExamOut)
def create_exam(data: schemas.ExamCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    return crud.create_exam(db, data)

@router.get("/{id}", response_model=schemas.ExamOut)
def get_exam(id: int, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    obj = crud.get_by_id(db, models.Exam, id)
    if not obj: raise HTTPException(404, "Exam not found")
    return obj

@router.put("/{id}", response_model=schemas.ExamOut)
def update_exam(id: int, data: schemas.ExamCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    return crud.update_exam(db, id, data)

@router.delete("/{id}")
def delete_exam(id: int, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.delete_by_id(db, models.Exam, id)
    if not obj: raise HTTPException(404, "Exam not found")
    return {"ok": True}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/students", tags=["students"])


@router.get("/", response_model=list[schemas.StudentOut])
def list_students(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    return crud.get_all(db, models.Student, skip, limit)


@router.post("/", response_model=schemas.StudentOut)
def create_student(
    data: schemas.StudentCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("admin"))
):
    obj = models.Student(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=schemas.StudentOut)
def get_student(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    obj = crud.get_by_id(db, models.Student, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    return obj


@router.put("/{id}", response_model=schemas.StudentOut)
def update_student(
    id: int,
    data: schemas.StudentCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("admin"))
):
    obj = crud.get_by_id(db, models.Student, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    for key, value in data.dict().items():
        setattr(obj, key, value)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}")
def delete_student(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("admin"))
):
    deleted = crud.delete_by_id(db, models.Student, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"ok": True}

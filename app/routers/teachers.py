from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/teachers", tags=["teachers"])


@router.get("/", response_model=list[schemas.TeacherOut])
def list_teachers(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    return crud.get_all(db, models.Teacher, skip, limit)


@router.post("/", response_model=schemas.TeacherOut)
def create_teacher(
    data: schemas.TeacherCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("admin"))
):
    obj = models.Teacher(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=schemas.TeacherOut)
def get_teacher(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    obj = crud.get_by_id(db, models.Teacher, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return obj


@router.put("/{id}", response_model=schemas.TeacherOut)
def update_teacher(
    id: int,
    data: schemas.TeacherCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("admin"))
):
    obj = crud.get_by_id(db, models.Teacher, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Teacher not found")
    for key, value in data.dict().items():
        setattr(obj, key, value)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}")
def delete_teacher(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("admin"))
):
    deleted = crud.delete_by_id(db, models.Teacher, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return {"ok": True}

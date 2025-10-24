from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/subjects", tags=["subjects"])


@router.get("/", response_model=list[schemas.SubjectOut])
def list_subjects(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    return crud.get_all(db, models.Subject, skip, limit)


@router.post("/", response_model=schemas.SubjectOut)
def create_subject(
    data: schemas.SubjectCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("teacher", "admin"))
):
    obj = models.Subject(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=schemas.SubjectOut)
def get_subject(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    obj = crud.get_by_id(db, models.Subject, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Subject not found")
    return obj


@router.put("/{id}", response_model=schemas.SubjectOut)
def update_subject(
    id: int,
    data: schemas.SubjectCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("teacher", "admin"))
):
    obj = crud.get_by_id(db, models.Subject, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Subject not found")
    for key, value in data.dict().items():
        setattr(obj, key, value)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}")
def delete_subject(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("teacher", "admin"))
):
    deleted = crud.delete_by_id(db, models.Subject, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Subject not found")
    return {"ok": True}

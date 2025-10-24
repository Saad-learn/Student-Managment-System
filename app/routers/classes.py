from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/classes", tags=["classes"])


@router.get("/", response_model=list[schemas.ClassOut])
def list_classes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    return crud.get_all(db, models.Class, skip, limit)


@router.post("/", response_model=schemas.ClassOut)
def create_class(
    data: schemas.ClassCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("teacher", "admin"))
):
    return crud.create_class(db, data)


@router.get("/{id}", response_model=schemas.ClassOut)
def get_class(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.get_current_user)
):
    obj = crud.get_by_id(db, models.Class, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Class not found")
    return obj


@router.put("/{id}", response_model=schemas.ClassOut)
def update_class(
    id: int,
    data: schemas.ClassCreate,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("teacher", "admin"))
):
    obj = crud.get_by_id(db, models.Class, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Class not found")
    for key, value in data.dict().items():
        setattr(obj, key, value)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}")
def delete_class(
    id: int,
    db: Session = Depends(database.get_db),
    current=Depends(auth.require_role("teacher", "admin"))
):
    deleted = crud.delete_by_id(db, models.Class, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Class not found")
    return {"ok": True}

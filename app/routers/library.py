from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/library", tags=["library"])

@router.get("/", response_model=list[schemas.LibraryOut])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    return crud.get_all(db, models.Library, skip, limit)

@router.post("/", response_model=schemas.LibraryOut)
def add_book(data: schemas.LibraryCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = models.Library(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{id}", response_model=schemas.LibraryOut)
def get_book(id: int, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    obj = crud.get_by_id(db, models.Library, id)
    if not obj: raise HTTPException(404, "Book not found")
    return obj

@router.put("/{id}", response_model=schemas.LibraryOut)
def update_book(id: int, data: schemas.LibraryCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.get_by_id(db, models.Library, id)
    if not obj: raise HTTPException(404, "Book not found")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.delete("/{id}")
def delete_book(id: int, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.delete_by_id(db, models.Library, id)
    if not obj: raise HTTPException(404, "Book not found")
    return {"ok": True}

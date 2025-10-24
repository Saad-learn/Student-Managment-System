from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/fees", tags=["fees"])

@router.get("/", response_model=list[schemas.FeeOut])
def list_fees(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    return crud.get_all(db, models.Fee, skip, limit)

@router.post("/", response_model=schemas.FeeOut)
def create_fee(data: schemas.FeeCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = models.Fee(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{id}", response_model=schemas.FeeOut)
def get_fee(id: int, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    obj = crud.get_by_id(db, models.Fee, id)
    if not obj: raise HTTPException(404, "Fee not found")
    return obj

@router.put("/{id}", response_model=schemas.FeeOut)
def update_fee(id: int, data: schemas.FeeCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.get_by_id(db, models.Fee, id)
    if not obj: raise HTTPException(404, "Fee not found")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.delete("/{id}")
def delete_fee(id: int, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.delete_by_id(db, models.Fee, id)
    if not obj: raise HTTPException(404, "Fee not found")
    return {"ok": True}

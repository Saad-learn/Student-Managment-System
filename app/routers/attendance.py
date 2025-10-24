from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/attendance", tags=["attendance"])

@router.get("/", response_model=list[schemas.AttendanceOut])
def list_attendance(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    return crud.get_all(db, models.Attendance, skip, limit)

@router.post("/", response_model=schemas.AttendanceOut)
def mark_attendance(data: schemas.AttendanceCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = models.Attendance(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{id}", response_model=schemas.AttendanceOut)
def get_attendance(id: int, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    obj = crud.get_by_id(db, models.Attendance, id)
    if not obj: raise HTTPException(404, "Attendance not found")
    return obj

@router.put("/{id}", response_model=schemas.AttendanceOut)
def update_attendance(id: int, data: schemas.AttendanceCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.get_by_id(db, models.Attendance, id)
    if not obj: raise HTTPException(404, "Attendance not found")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.delete("/{id}")
def delete_attendance(id: int, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    obj = crud.delete_by_id(db, models.Attendance, id)
    if not obj: raise HTTPException(404, "Attendance not found")
    return {"ok": True}

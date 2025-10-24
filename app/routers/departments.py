from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, crud

router = APIRouter(prefix="/departments", tags=["departments"])

@router.get("/", response_model=list[schemas.DepartmentOut])
def list_departments(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    return crud.get_all(db, models.Department, skip, limit)

@router.post("/", response_model=schemas.DepartmentOut)
def create_department(data: schemas.DepartmentCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    dep = models.Department(**data.dict())
    db.add(dep); db.commit(); db.refresh(dep)
    return dep

@router.get("/{id}", response_model=schemas.DepartmentOut)
def get_department(id: int, db: Session = Depends(database.get_db), current=Depends(auth.get_current_user)):
    dep = crud.get_by_id(db, models.Department, id)
    if not dep:
        raise HTTPException(404, "Department not found")
    return dep

@router.put("/{id}", response_model=schemas.DepartmentOut)
def update_department(id: int, data: schemas.DepartmentCreate, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    dep = crud.get_by_id(db, models.Department, id)
    if not dep:
        raise HTTPException(404, "Department not found")
    for k, v in data.dict().items():
        setattr(dep, k, v)
    db.add(dep); db.commit(); db.refresh(dep)
    return dep

@router.delete("/{id}")
def delete_department(id: int, db: Session = Depends(database.get_db), current=Depends(auth.require_role("teacher", "admin"))):
    dep = crud.delete_by_id(db, models.Department, id)
    if not dep:
        raise HTTPException(404, "Department not found")
    return {"ok": True}

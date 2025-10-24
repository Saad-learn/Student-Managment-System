from sqlalchemy.orm import Session
from . import models, schemas


# -------------------------------
# Generic Get/Delete
# -------------------------------
def get_all(db: Session, model, skip: int = 0, limit: int = 100):
    return db.query(model).offset(skip).limit(limit).all()


def get_by_id(db: Session, model, id: int):
    return db.query(model).filter(model.id == id).first()


def delete_by_id(db: Session, model, id: int):
    obj = db.query(model).filter(model.id == id).first()
    if obj:
        db.delete(obj)
        db.commit()
        return True
    return False


# -------------------------------
# Create Functions
# -------------------------------
def create_user(db: Session, data: schemas.UserCreate):
    user = models.User(**data.dict())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def create_department(db: Session, data: schemas.DepartmentCreate):
    dept = models.Department(**data.dict())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept


def create_class(db: Session, data: schemas.ClassCreate):
    class_obj = models.Class(**data.dict())
    db.add(class_obj)
    db.commit()
    db.refresh(class_obj)
    return class_obj


def create_subject(db: Session, data: schemas.SubjectCreate):
    subject = models.Subject(**data.dict())
    db.add(subject)
    db.commit()
    db.refresh(subject)
    return subject


def create_student(db: Session, data: schemas.StudentCreate):
    student = models.Student(**data.dict())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def create_teacher(db: Session, data: schemas.TeacherCreate):
    teacher = models.Teacher(**data.dict())
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher


def create_exam(db: Session, data: schemas.ExamCreate):
    exam = models.Exam(**data.dict())
    db.add(exam)
    db.commit()
    db.refresh(exam)
    return exam


def create_result(db: Session, data: schemas.ResultCreate):
    result = models.Result(**data.dict())
    db.add(result)
    db.commit()
    db.refresh(result)
    return result


def create_fee(db: Session, data: schemas.FeeCreate):
    fee = models.Fee(**data.dict())
    db.add(fee)
    db.commit()
    db.refresh(fee)
    return fee


def create_library_record(db: Session, data: schemas.LibraryCreate):
    record = models.Library(**data.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def create_attendance(db: Session, data: schemas.AttendanceCreate):
    attendance = models.Attendance(**data.dict())
    db.add(attendance)
    db.commit()
    db.refresh(attendance)
    return attendance

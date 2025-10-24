from pydantic import BaseModel
from datetime import date

# -------------------------------
# User Schemas
# -------------------------------
class UserBase(BaseModel):
    username: str
    password: str
    full_name: str | None = None
    role: str | None = None

class UserCreate(UserBase):
    pass

class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Department Schemas
# -------------------------------
class DepartmentBase(BaseModel):
    name: str
    description: str | None = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentOut(DepartmentBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Class Schemas
# -------------------------------
class ClassBase(BaseModel):
    name: str
    department_id: int

class ClassCreate(ClassBase):
    pass

class ClassOut(ClassBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Subject Schemas
# -------------------------------
class SubjectBase(BaseModel):
    name: str
    department_id: int
    class_id: int | None = None

class SubjectCreate(SubjectBase):
    pass

class SubjectOut(SubjectBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Student Schemas
# -------------------------------
class StudentBase(BaseModel):
    name: str
    roll_no: str
    class_id: int
    user_id: int

class StudentCreate(StudentBase):
    pass

class StudentOut(StudentBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Teacher Schemas
# -------------------------------
class TeacherBase(BaseModel):
    name: str
    user_id: int
    subject_id: int

class TeacherCreate(TeacherBase):
    pass

class TeacherOut(TeacherBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Exam Schemas
# -------------------------------
class ExamBase(BaseModel):
    title: str
    subject_id: int
    exam_date: date

class ExamCreate(ExamBase):
    pass

class ExamOut(ExamBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Result Schemas
# -------------------------------
class ResultBase(BaseModel):
    student_id: int
    exam_id: int
    marks: float
    remarks: str | None = None

class ResultCreate(ResultBase):
    pass

class ResultOut(ResultBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Fee Schemas
# -------------------------------
class FeeBase(BaseModel):
    student_id: int
    amount: float
    paid_on: date | None = None
    status: str = "pending"

class FeeCreate(FeeBase):
    pass

class FeeOut(FeeBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Library Schemas
# -------------------------------
class LibraryBase(BaseModel):
    book_name: str
    issued_to: int
    issue_date: date
    return_date: date | None = None

class LibraryCreate(LibraryBase):
    pass

class LibraryOut(LibraryBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Attendance Schemas
# -------------------------------
class AttendanceBase(BaseModel):
    student_id: int
    attendance_date: date
    status: str

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceOut(AttendanceBase):
    id: int

    class Config:
        from_attributes = True


# -------------------------------
# Token Schemas (for Authentication)
# -------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: int | None = None

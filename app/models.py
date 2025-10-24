from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from .database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(String)
    students = relationship("Student", back_populates="user")
    teachers = relationship("Teacher", back_populates="user")


class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)
    classes = relationship("Class", back_populates="department")
    subjects = relationship("Subject", back_populates="department")


class Class(Base):
    __tablename__ = "classes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    department = relationship("Department", back_populates="classes")
    students = relationship("Student", back_populates="class_")
    subjects = relationship("Subject", back_populates="class_")


class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    class_id = Column(Integer, ForeignKey("classes.id"), nullable=True)
    department = relationship("Department", back_populates="subjects")
    class_ = relationship("Class", back_populates="subjects")
    teachers = relationship("Teacher", back_populates="subject")
    exams = relationship("Exam", back_populates="subject")


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    roll_no = Column(String, unique=True, nullable=False)
    class_id = Column(Integer, ForeignKey("classes.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    class_ = relationship("Class", back_populates="students")
    user = relationship("User", back_populates="students")
    results = relationship("Result", back_populates="student")
    fees = relationship("Fee", back_populates="student")
    attendance = relationship("Attendance", back_populates="student")


class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    user = relationship("User", back_populates="teachers")
    subject = relationship("Subject", back_populates="teachers")


class Exam(Base):
    __tablename__ = "exams"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    exam_date = Column(Date)
    subject = relationship("Subject", back_populates="exams")
    results = relationship("Result", back_populates="exam")


class Result(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)
    marks = Column(Float)
    remarks = Column(String)
    student = relationship("Student", back_populates="results")
    exam = relationship("Exam", back_populates="results")


class Fee(Base):
    __tablename__ = "fees"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    amount = Column(Float, nullable=False)
    paid_on = Column(Date)
    status = Column(String, default="pending")
    student = relationship("Student", back_populates="fees")


class Library(Base):
    __tablename__ = "library"
    id = Column(Integer, primary_key=True, index=True)
    book_name = Column(String, nullable=False)
    issued_to = Column(Integer, ForeignKey("students.id"))
    issue_date = Column(Date)
    return_date = Column(Date)


class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    attendance_date = Column(Date, nullable=False)
    status = Column(String, nullable=False)
    student = relationship("Student", back_populates="attendance")

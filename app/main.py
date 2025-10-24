from fastapi import FastAPI
from . import models, database
from .routers import users, students, teachers, classes, subjects, departments, exams, results, fees, library, attendance

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Student Management API")

app.include_router(users.router)
app.include_router(students.router)
app.include_router(teachers.router)
app.include_router(classes.router)
app.include_router(subjects.router)
app.include_router(departments.router)
app.include_router(exams.router)
app.include_router(results.router)
app.include_router(fees.router)
app.include_router(library.router)
app.include_router(attendance.router)

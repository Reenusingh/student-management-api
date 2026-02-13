from fastapi import FastAPI
from .database import Base, engine
from .routers import students, users

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Student Management API")

app.include_router(students.router)
app.include_router(users.router)

@app.get("/")
def home():
    return {"message":"Welcome to the Student Management API!"}
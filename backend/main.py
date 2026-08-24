from fastapi import FastAPI

from database import Base, engine
import models

from routes.students import router as student_router
from routes.auth import router as auth_router
from routes.attendance import router as attendance_router
from routes.results import router as result_router
from routes.profile import router as profile_router


app = FastAPI(
    title="TKP College of Engineering and Technology",
    description="Student Management System",
    version="1.0.0"
)


Base.metadata.create_all(bind=engine)


app.include_router(student_router)
app.include_router(auth_router)
app.include_router(attendance_router)
app.include_router(result_router)
app.include_router(profile_router)


@app.get("/")
def home():
    return {
        "message": "TKP College of Engineering and Technology API is running"
    }
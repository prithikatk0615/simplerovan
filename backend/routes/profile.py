from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Student


router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


# =========================
# GET STUDENT PROFILE
# =========================

@router.get("/{student_id}")
def get_profile(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    return {
        "roll_no": student.roll_no,
        "name": student.name,
        "admission_no": student.admission_no,
        "register_no": student.register_no,

        "nationality": student.nationality,
        "community": student.community,

        "date_of_joining": student.date_of_joining,
        "batch": student.batch,

        "programme": student.programme,
        "semester": student.semester,
        "department": student.department,

        "date_of_birth": student.date_of_birth,
        "gender": student.gender,

        "student_mobile": student.student_mobile,

        "father_name": student.father_name,
        "father_mobile": student.father_mobile,

        "mother_name": student.mother_name,
        "mother_mobile": student.mother_mobile
    }
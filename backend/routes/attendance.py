from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Attendance, Student
from schemas import AttendanceCreate


router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


# =========================
# ADD ATTENDANCE
# =========================

@router.post("/")
def create_attendance(
    data: AttendanceCreate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if data.present > data.total:
        raise HTTPException(
            status_code=400,
            detail="Present days cannot be greater than total days"
        )

    percentage = 0

    if data.total > 0:
        percentage = (data.present / data.total) * 100

    attendance = Attendance(
        student_id=data.student_id,
        subject=data.subject,
        present=data.present,
        total=data.total,
        percentage=percentage
    )

    db.add(attendance)
    db.commit()
    db.refresh(attendance)

    return {
        "message": "Attendance added successfully",
        "attendance_id": attendance.id
    }


# =========================
# GET ALL ATTENDANCE
# =========================

@router.get("/")
def get_all_attendance(
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).all()

    return attendance


# =========================
# GET STUDENT ATTENDANCE
# =========================

@router.get("/student/{student_id}")
def get_student_attendance(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    attendance = db.query(Attendance).filter(
        Attendance.student_id == student_id
    ).all()

    return attendance


# =========================
# UPDATE ATTENDANCE
# =========================

@router.put("/{attendance_id}")
def update_attendance(
    attendance_id: int,
    data: AttendanceCreate,
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance not found"
        )

    if data.present > data.total:
        raise HTTPException(
            status_code=400,
            detail="Present days cannot be greater than total days"
        )

    percentage = 0

    if data.total > 0:
        percentage = (data.present / data.total) * 100

    attendance.student_id = data.student_id
    attendance.subject = data.subject
    attendance.present = data.present
    attendance.total = data.total
    attendance.percentage = percentage

    db.commit()

    return {
        "message": "Attendance updated successfully"
    }


# =========================
# DELETE ATTENDANCE
# =========================

@router.delete("/{attendance_id}")
def delete_attendance(
    attendance_id: int,
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance not found"
        )

    db.delete(attendance)
    db.commit()

    return {
        "message": "Attendance deleted successfully"
    }
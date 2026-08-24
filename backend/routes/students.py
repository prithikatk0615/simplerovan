from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import User, Student
from schemas import StudentCreate, StudentUpdate


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# =========================
# CREATE STUDENT
# =========================

@router.post("/")
def create_student(
    data: StudentCreate,
    db: Session = Depends(get_db)
):

    # Check username
    existing_user = db.query(User).filter(
        User.username == data.username
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    # Check roll number
    existing_student = db.query(Student).filter(
        Student.roll_no == data.roll_no
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Roll number already exists"
        )

    # Create user
    user = User(
        username=data.username,
        password=data.password,
        role="student"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    # Create student
    student = Student(
        user_id=user.id,

        roll_no=data.roll_no,
        name=data.name,

        admission_no=data.admission_no,
        register_no=data.register_no,

        nationality=data.nationality,
        community=data.community,

        date_of_joining=data.date_of_joining,
        batch=data.batch,

        programme=data.programme,
        semester=data.semester,
        department=data.department,

        date_of_birth=data.date_of_birth,
        gender=data.gender,

        student_mobile=data.student_mobile,

        father_name=data.father_name,
        father_mobile=data.father_mobile,

        mother_name=data.mother_name,
        mother_mobile=data.mother_mobile
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return {
        "message": "Student created successfully",
        "student_id": student.id
    }


# =========================
# GET ALL STUDENTS
# =========================

@router.get("/")
def get_students(
    db: Session = Depends(get_db)
):

    students = db.query(Student).all()

    return students


# =========================
# GET STUDENT BY ID
# =========================

@router.get("/{student_id}")
def get_student(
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

    return student


# =========================
# UPDATE STUDENT
# =========================

@router.put("/{student_id}")
def update_student(
    student_id: int,
    data: StudentUpdate,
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

    update_data = data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return {
        "message": "Student updated successfully"
    }


# =========================
# DELETE STUDENT
# =========================

@router.delete("/{student_id}")
def delete_student(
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

    user = db.query(User).filter(
        User.id == student.user_id
    ).first()

    db.delete(student)

    if user:
        db.delete(user)

    db.commit()

    return {
        "message": "Student deleted successfully"
    }
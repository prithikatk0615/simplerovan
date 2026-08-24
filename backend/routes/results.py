from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Result, Student
from schemas import ResultCreate


router = APIRouter(
    prefix="/results",
    tags=["Results"]
)


# =========================
# ADD RESULT
# =========================

@router.post("/")
def create_result(
    data: ResultCreate,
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

    result = Result(
        student_id=data.student_id,
        semester=data.semester,
        subject_code=data.subject_code,
        subject_name=data.subject_name,
        marks=data.marks,
        grade=data.grade,
        result=data.result
    )

    db.add(result)
    db.commit()
    db.refresh(result)

    return {
        "message": "Result added successfully",
        "result_id": result.id
    }


# =========================
# GET ALL RESULTS
# =========================

@router.get("/")
def get_all_results(
    db: Session = Depends(get_db)
):

    results = db.query(Result).all()

    return results


# =========================
# GET STUDENT RESULTS
# =========================

@router.get("/student/{student_id}")
def get_student_results(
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

    results = db.query(Result).filter(
        Result.student_id == student_id
    ).all()

    return results


# =========================
# GET RESULTS BY SEMESTER
# =========================

@router.get("/student/{student_id}/semester/{semester}")
def get_semester_results(
    student_id: int,
    semester: int,
    db: Session = Depends(get_db)
):

    results = db.query(Result).filter(
        Result.student_id == student_id,
        Result.semester == semester
    ).all()

    return results


# =========================
# UPDATE RESULT
# =========================

@router.put("/{result_id}")
def update_result(
    result_id: int,
    data: ResultCreate,
    db: Session = Depends(get_db)
):

    result = db.query(Result).filter(
        Result.id == result_id
    ).first()

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Result not found"
        )

    result.student_id = data.student_id
    result.semester = data.semester
    result.subject_code = data.subject_code
    result.subject_name = data.subject_name
    result.marks = data.marks
    result.grade = data.grade
    result.result = data.result

    db.commit()

    return {
        "message": "Result updated successfully"
    }


# =========================
# DELETE RESULT
# =========================

@router.delete("/{result_id}")
def delete_result(
    result_id: int,
    db: Session = Depends(get_db)
):

    result = db.query(Result).filter(
        Result.id == result_id
    ).first()

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Result not found"
        )

    db.delete(result)
    db.commit()

    return {
        "message": "Result deleted successfully"
    }
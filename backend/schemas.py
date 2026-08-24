from pydantic import BaseModel
from typing import Optional


# =========================
# USER SCHEMAS
# =========================

class UserCreate(BaseModel):
    username: str
    password: str
    role: str


# =========================
# STUDENT SCHEMAS
# =========================

class StudentCreate(BaseModel):

    username: str
    password: str

    roll_no: str
    name: str

    admission_no: Optional[str] = None
    register_no: Optional[str] = None

    nationality: Optional[str] = None
    community: Optional[str] = None

    date_of_joining: Optional[str] = None
    batch: Optional[str] = None

    programme: Optional[str] = None
    semester: Optional[str] = None
    department: Optional[str] = None

    date_of_birth: Optional[str] = None
    gender: Optional[str] = None

    student_mobile: Optional[str] = None

    father_name: Optional[str] = None
    father_mobile: Optional[str] = None

    mother_name: Optional[str] = None
    mother_mobile: Optional[str] = None


class StudentUpdate(BaseModel):

    name: Optional[str] = None
    admission_no: Optional[str] = None
    register_no: Optional[str] = None

    nationality: Optional[str] = None
    community: Optional[str] = None

    date_of_joining: Optional[str] = None
    batch: Optional[str] = None

    programme: Optional[str] = None
    semester: Optional[str] = None
    department: Optional[str] = None

    date_of_birth: Optional[str] = None
    gender: Optional[str] = None

    student_mobile: Optional[str] = None

    father_name: Optional[str] = None
    father_mobile: Optional[str] = None

    mother_name: Optional[str] = None
    mother_mobile: Optional[str] = None


# =========================
# ATTENDANCE SCHEMAS
# =========================

class AttendanceCreate(BaseModel):

    student_id: int

    subject: str

    present: int

    total: int


# =========================
# RESULT SCHEMAS
# =========================

class ResultCreate(BaseModel):

    student_id: int

    semester: int

    subject_code: Optional[str] = None

    subject_name: str

    marks: Optional[int] = None

    grade: Optional[str] = None

    result: Optional[str] = None
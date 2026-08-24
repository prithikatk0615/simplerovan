from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


# =========================
# USERS TABLE
# =========================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

    role = Column(String(20), nullable=False)
    # role = admin / student

    student = relationship(
        "Student",
        back_populates="user",
        uselist=False
    )


# =========================
# STUDENTS TABLE
# =========================

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    roll_no = Column(String(30), unique=True, nullable=False)

    name = Column(String(100), nullable=False)

    admission_no = Column(String(50))

    register_no = Column(String(50))

    nationality = Column(String(30))

    community = Column(String(30))

    date_of_joining = Column(String(20))

    batch = Column(String(20))

    programme = Column(String(150))

    semester = Column(String(50))

    department = Column(String(100))

    date_of_birth = Column(String(20))

    gender = Column(String(20))

    student_mobile = Column(String(15))

    father_name = Column(String(100))

    father_mobile = Column(String(15))

    mother_name = Column(String(100))

    mother_mobile = Column(String(15))

    user = relationship(
        "User",
        back_populates="student"
    )

    attendance = relationship(
        "Attendance",
        back_populates="student",
        cascade="all, delete"
    )

    results = relationship(
        "Result",
        back_populates="student",
        cascade="all, delete"
    )


# =========================
# ATTENDANCE TABLE
# =========================

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    subject = Column(String(100), nullable=False)

    present = Column(Integer, default=0)

    total = Column(Integer, default=0)

    percentage = Column(Float, default=0.0)

    student = relationship(
        "Student",
        back_populates="attendance"
    )


# =========================
# RESULTS TABLE
# =========================

class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    semester = Column(Integer, nullable=False)

    subject_code = Column(String(30))

    subject_name = Column(String(150), nullable=False)

    marks = Column(Integer)

    grade = Column(String(5))

    result = Column(String(20))

    student = relationship(
        "Student",
        back_populates="results"
    )
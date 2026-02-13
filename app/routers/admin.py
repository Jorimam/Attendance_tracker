from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.models.student import Student
from app.models.attendance import Attendance
from app.schemas.student import StudentResponse
from app.schemas.attendance import AttendanceResponse, AttendanceListResponse
from app.core.security import get_current_admin_user

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/students", response_model=List[StudentResponse])
def get_all_students(
    current_user: Student = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    students = db.query(Student).all()
    return students


@router.get("/attendance", response_model=AttendanceListResponse)
def get_attendance_records(
    current_user: Student = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    attendance_records = db.query(Attendance).order_by(Attendance.login_time.desc()).all()
    return {"attendance_records": attendance_records}

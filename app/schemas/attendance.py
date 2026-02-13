from pydantic import BaseModel
from datetime import datetime
from typing import List


class AttendanceResponse(BaseModel):
    id: int
    student_id: int
    login_time: datetime

    class Config:
        from_attributes = True


class AttendanceListResponse(BaseModel):
    attendance_records: List[AttendanceResponse]

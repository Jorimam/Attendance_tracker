from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta

from app.db.session import get_db
from app.models.student import Student
from app.models.attendance import Attendance
from app.schemas.student import StudentCreate, StudentLogin, StudentResponse, Token
from app.core.security import get_password_hash, verify_password, create_access_token
from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=StudentResponse)
def register_student(student: StudentCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    db_user = db.query(Student).filter(Student.email == student.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if this is the first user (make them admin)
    user_count = db.query(Student).count()
    is_admin = user_count == 0
    
    # Create new student
    hashed_password = get_password_hash(student.password)
    db_student = Student(
        name=student.name,
        email=student.email,
        hashed_password=hashed_password,
        is_admin=is_admin
    )
    
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    
    return db_student


@router.post("/login", response_model=Token)
def login_student(student_credentials: StudentLogin, db: Session = Depends(get_db)):
    # Authenticate user
    user = db.query(Student).filter(Student.email == student_credentials.email).first()
    if not user or not verify_password(student_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Update login count
    user.login_count += 1
    db.commit()
    
    # Create attendance record
    attendance_record = Attendance(student_id=user.id)
    db.add(attendance_record)
    db.commit()
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

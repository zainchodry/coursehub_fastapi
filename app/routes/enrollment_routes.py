from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.enrollment import Enrollment
from app.models.course import Course
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentResponse
from app.utils.dependencies import StudentDep, CurrentUserDep, AdminDep

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/", response_model=EnrollmentResponse)
def enroll_course(
    data: EnrollmentCreate,
    current_user: StudentDep,
    db: Session = Depends(get_db)
):
    course = db.query(Course).get(data.course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    existing = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == data.course_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Already enrolled in this course")

    enrollment = Enrollment(
        student_id=current_user.id,
        course_id=data.course_id,
        status="pending",
        whatsapp_group_link=data.whatsapp_group_link
    )
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment

@router.get("/", response_model=list[EnrollmentResponse])
def get_enrollments(
    current_user: CurrentUserDep,
    db: Session = Depends(get_db)
):
    if current_user.role == "admin":
        return db.query(Enrollment).all()
    # Student sees their own
    return db.query(Enrollment).filter(Enrollment.student_id == current_user.id).all()

@router.delete("/{enrollment_id}")
def cancel_enrollment(
    enrollment_id: int,
    current_user: StudentDep,
    db: Session = Depends(get_db)
):
    enrollment = db.query(Enrollment).get(enrollment_id)
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
        
    if enrollment.student_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
        
    db.delete(enrollment)
    db.commit()
    return {"message": "Enrollment cancelled"}
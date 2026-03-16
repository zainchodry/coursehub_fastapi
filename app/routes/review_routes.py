from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.sql import func

from app.database import get_db
from app.models.review import CourseReview, CourseProgress
from app.models.enrollment import Enrollment
from app.schemas.review_schema import ReviewCreate, ReviewResponse, ProgressUpdate, ProgressResponse
from app.utils.dependencies import StudentDep, CurrentUserDep

router = APIRouter(tags=["Reviews & Progress"])

@router.post("/reviews/", response_model=ReviewResponse)
def create_review(
    data: ReviewCreate,
    current_user: StudentDep,
    db: Session = Depends(get_db)
):
    enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == data.course_id,
        Enrollment.status == "active"
    ).first()
    
    if not enrollment:
        raise HTTPException(status_code=403, detail="Must be actively enrolled to review")
        
    existing = db.query(CourseReview).filter(
        CourseReview.student_id == current_user.id,
        CourseReview.course_id == data.course_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Already reviewed this course")

    review = CourseReview(
        student_id=current_user.id,
        course_id=data.course_id,
        rating=data.rating,
        comment=data.comment
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return review

@router.get("/reviews/course/{course_id}", response_model=list[ReviewResponse])
def get_course_reviews(course_id: int, db: Session = Depends(get_db)):
    return db.query(CourseReview).filter(CourseReview.course_id == course_id).all()

@router.post("/progress/{lesson_id}", response_model=ProgressResponse)
def update_progress(
    lesson_id: int,
    data: ProgressUpdate,
    current_user: StudentDep,
    db: Session = Depends(get_db)
):
    progress = db.query(CourseProgress).filter(
        CourseProgress.student_id == current_user.id,
        CourseProgress.lesson_id == lesson_id
    ).first()
    
    if not progress:
        progress = CourseProgress(
            student_id=current_user.id,
            lesson_id=lesson_id,
            completed=data.completed,
            completed_at=func.now() if data.completed else None
        )
        db.add(progress)
    else:
        progress.completed = data.completed
        progress.completed_at = func.now() if data.completed else None
        
    db.commit()
    db.refresh(progress)
    return progress

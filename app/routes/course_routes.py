from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database import get_db
from app.models.course import Course, CourseCategory
from app.schemas.course_schema import CourseCreate, CourseUpdate, CourseResponse
from app.schemas.common_schema import PaginatedResponse
from app.utils.dependencies import InstructorDep, AdminDep, CurrentUserDep

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=CourseResponse)
def create_course(
    course: CourseCreate,
    current_user: InstructorDep,
    db: Session = Depends(get_db)
):
    category = db.query(CourseCategory).get(course.category_id)
    if not category:
        raise HTTPException(status_code=400, detail="Category not found")

    new_course = Course(
        **course.model_dump(),
        instructor_id=current_user.id
    )
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course

@router.get("/", response_model=PaginatedResponse[CourseResponse])
def get_courses(
    category_id: int | None = None,
    difficulty: str | None = None,
    q: str | None = None,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(Course)
    
    if category_id:
        query = query.filter(Course.category_id == category_id)
    if difficulty:
        query = query.filter(Course.difficulty_level == difficulty)
    if q:
        query = query.filter(or_(Course.title.ilike(f"%{q}%"), Course.description.ilike(f"%{q}%")))

    total = query.count()
    courses = query.offset((page - 1) * size).limit(size).all()
    
    return {
        "items": courses,
        "total": total,
        "page": page,
        "size": size,
        "pages": (total + size - 1) // size
    }

@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).get(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{course_id}", response_model=CourseResponse)
def update_course(
    course_id: int,
    course_update: CourseUpdate,
    current_user: InstructorDep,
    db: Session = Depends(get_db)
):
    course = db.query(Course).get(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    if course.instructor_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to edit this course")

    for key, value in course_update.model_dump(exclude_unset=True).items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)
    return course

@router.delete("/{course_id}")
def delete_course(
    course_id: int,
    current_user: InstructorDep,
    db: Session = Depends(get_db)
):
    course = db.query(Course).get(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    if course.instructor_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to delete this course")

    db.delete(course)
    db.commit()
    return {"message": "Course deleted"}

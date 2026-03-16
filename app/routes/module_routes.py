from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.course import Course, CourseModule, Lesson
from app.schemas.course_schema import ModuleCreate, ModuleResponse, LessonCreate, LessonResponse
from app.utils.dependencies import InstructorDep, CurrentUserDep

router = APIRouter(prefix="/modules", tags=["Modules & Lessons"])

@router.post("/module", response_model=ModuleResponse)
def create_module(
    data: ModuleCreate,
    current_user: InstructorDep,
    db: Session = Depends(get_db)
):
    course = db.query(Course).get(data.course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    if course.instructor_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    module = CourseModule(
        title=data.title,
        course_id=data.course_id
    )
    db.add(module)
    db.commit()
    db.refresh(module)
    return module

@router.post("/lesson", response_model=LessonResponse)
def create_lesson(
    data: LessonCreate,
    current_user: InstructorDep,
    db: Session = Depends(get_db)
):
    module = db.query(CourseModule).get(data.module_id)
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")
        
    if module.course.instructor_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    lesson = Lesson(
        title=data.title,
        content=data.content,
        video_url=data.video_url,
        module_id=data.module_id
    )
    db.add(lesson)
    db.commit()
    db.refresh(lesson)
    return lesson

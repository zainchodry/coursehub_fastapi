from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.course import CourseCategory
from app.schemas.course_schema import CategoryCreate, CategoryResponse
from app.utils.dependencies import AdminDep

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryResponse)
def create_category(
    data: CategoryCreate,
    current_user: AdminDep,
    db: Session = Depends(get_db)
):
    category = CourseCategory(
        name=data.name,
        description=data.description
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.get("/", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return db.query(CourseCategory).all()

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.user import User
from app.models.course import Course
from app.models.enrollment import Enrollment, Payment
from app.schemas.user_schema import UserResponse, UserAdminUpdate
from app.schemas.common_schema import PaginatedResponse
from app.utils.dependencies import AdminDep

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/users", response_model=PaginatedResponse[UserResponse])
def list_users(
    current_user: AdminDep,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(User)
    total = query.count()
    users = query.offset((page - 1) * size).limit(size).all()
    
    return {
        "items": users,
        "total": total,
        "page": page,
        "size": size,
        "pages": (total + size - 1) // size
    }

@router.put("/users/{user_id}/role", response_model=UserResponse)
def update_user_role(
    user_id: int,
    data: UserAdminUpdate,
    current_user: AdminDep,
    db: Session = Depends(get_db)
):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    if data.role:
        user.role = data.role
    if data.is_active is not None:
        user.is_active = data.is_active
        
    db.commit()
    db.refresh(user)
    return user

@router.get("/dashboard")
def admin_dashboard(
    current_user: AdminDep,
    db: Session = Depends(get_db)
):
    total_users = db.query(User).count()
    total_courses = db.query(Course).count()
    total_enrollments = db.query(Enrollment).count()
    
    # Calculate revenue from successful payments
    revenue = db.query(func.sum(Payment.amount)).filter(Payment.status == "success").scalar() or 0
    
    return {
        "total_users": total_users,
        "total_courses": total_courses,
        "total_enrollments": total_enrollments,
        "total_revenue": revenue
    }

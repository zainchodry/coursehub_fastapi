from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class ReviewCreate(BaseModel):
    course_id: int
    rating: int
    comment: Optional[str] = None

class ReviewResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    rating: int
    comment: Optional[str] = None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class ProgressUpdate(BaseModel):
    completed: bool

class ProgressResponse(BaseModel):
    id: int
    student_id: int
    lesson_id: int
    completed: bool
    completed_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

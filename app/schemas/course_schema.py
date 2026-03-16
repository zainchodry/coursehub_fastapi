from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

class LessonBase(BaseModel):
    title: str
    content: Optional[str] = None
    video_url: Optional[str] = None

class LessonCreate(LessonBase):
    module_id: int

class LessonResponse(LessonBase):
    id: int
    module_id: int
    model_config = ConfigDict(from_attributes=True)

class ModuleBase(BaseModel):
    title: str

class ModuleCreate(ModuleBase):
    course_id: int

class ModuleResponse(ModuleBase):
    id: int
    course_id: int
    lessons: List[LessonResponse] = []
    model_config = ConfigDict(from_attributes=True)

class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: int
    duration: str
    difficulty_level: str
    whatsapp_group_link: Optional[str] = None
    max_students: Optional[int] = None
    thumbnail_url: Optional[str] = None
    is_published: bool = False

class CourseCreate(CourseBase):
    category_id: int

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None
    duration: Optional[str] = None
    difficulty_level: Optional[str] = None
    whatsapp_group_link: Optional[str] = None
    max_students: Optional[int] = None
    thumbnail_url: Optional[str] = None
    is_published: Optional[bool] = None
    category_id: Optional[int] = None

class CourseResponse(CourseBase):
    id: int
    instructor_id: int
    category_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    modules: List[ModuleResponse] = []
    model_config = ConfigDict(from_attributes=True)

class CourseFilter(BaseModel):
    category_id: Optional[int] = None
    difficulty: Optional[str] = None
    q: Optional[str] = None
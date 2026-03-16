from sqlalchemy import Column, Integer, String, ForeignKey, Text, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class CourseCategory(Base):

    __tablename__ = "course_categories"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(Text)

    courses = relationship("Course", back_populates="category")


class Course(Base):

    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    title = Column(String, index=True)
    description = Column(Text)
    price = Column(Integer)
    duration = Column(String)
    difficulty_level = Column(String)
    whatsapp_group_link = Column(String)
    
    max_students = Column(Integer, nullable=True)
    thumbnail_url = Column(String, nullable=True)
    is_published = Column(Boolean, default=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    instructor_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("course_categories.id"))

    category = relationship("CourseCategory", back_populates="courses")
    modules = relationship("CourseModule", back_populates="course")
    enrollments = relationship("Enrollment", back_populates="course")
    instructor = relationship("User", back_populates="courses_taught")
    reviews = relationship("CourseReview", back_populates="course")


class CourseModule(Base):

    __tablename__ = "course_modules"

    id = Column(Integer, primary_key=True)

    title = Column(String)

    course_id = Column(Integer, ForeignKey("courses.id"))

    course = relationship("Course", back_populates="modules")

    lessons = relationship("Lesson", back_populates="module")


class Lesson(Base):

    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True)

    title = Column(String)

    content = Column(Text)

    video_url = Column(String)

    module_id = Column(Integer, ForeignKey("course_modules.id"))

    module = relationship("CourseModule", back_populates="lessons")
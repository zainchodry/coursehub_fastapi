from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="student")
    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    profile = relationship("Profile", back_populates="user", uselist=False)
    enrollments = relationship("Enrollment", back_populates="student")
    courses_taught = relationship("Course", back_populates="instructor")
    reviews = relationship("CourseReview", back_populates="student")


class Profile(Base):

    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    full_name = Column(String)

    bio = Column(String)

    city = Column(String)

    whatsapp_number = Column(String)

    user = relationship("User", back_populates="profile")
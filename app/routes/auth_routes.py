from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User, Profile
from app.schemas.user_schema import UserRegister, UserLogin, UserResponse, ProfileUpdate, ChangePassword
from app.utils.dependencies import hash_password, verify_password, create_access_token, CurrentUserDep

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse)
def register(user: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),
        role="student"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    profile = Profile(user_id=new_user.id, full_name=new_user.username)
    db.add(profile)
    db.commit()

    return new_user

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid password")

    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me", response_model=UserResponse)
def get_me(current_user: CurrentUserDep):
    return current_user

@router.put("/profile", response_model=UserResponse)
def update_profile(profile: ProfileUpdate, current_user: CurrentUserDep, db: Session = Depends(get_db)):
    user_profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not user_profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    for key, value in profile.model_dump(exclude_unset=True).items():
        setattr(user_profile, key, value)
    db.commit()
    db.refresh(current_user)
    return current_user

@router.put("/change-password")
def change_password(data: ChangePassword, current_user: CurrentUserDep, db: Session = Depends(get_db)):
    if not verify_password(data.old_password, current_user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect old password")
    
    current_user.password = hash_password(data.new_password)
    db.commit()
    return {"message": "Password updated successfully"}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth_routes, course_routes, enrollment_routes, payment_routes, category_routes, module_routes, review_routes, admin_routes
from app.config import settings
from app.database import Base, engine

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(course_routes.router)
app.include_router(enrollment_routes.router)
app.include_router(payment_routes.router)
app.include_router(category_routes.router)
app.include_router(module_routes.router)
app.include_router(review_routes.router)
app.include_router(admin_routes.router)
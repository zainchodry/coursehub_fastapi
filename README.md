# CourseHub FastAPI

A production-grade, role-based course management platform built with FastAPI.

## Features
- Role-Based Access Control (Admin, Instructor, Student)
- Course Management
- Enrollment & Payments
- Course Reviews & Progress Tracking

## Setup
1. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your PostgreSQL configuration in `.env`.
4. Run server:
   ```bash
   fastapi dev app/main.py
   ```

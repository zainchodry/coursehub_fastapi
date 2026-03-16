from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.enrollment import Payment, Enrollment
from app.schemas.enrollment_schema import PaymentCreate, PaymentUpdate, PaymentResponse
from app.utils.dependencies import CurrentUserDep, AdminDep

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/", response_model=PaymentResponse)
def create_payment(
    data: PaymentCreate,
    current_user: CurrentUserDep,
    db: Session = Depends(get_db)
):
    enrollment = db.query(Enrollment).get(data.enrollment_id)
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
        
    if enrollment.student_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    payment = Payment(
        enrollment_id=data.enrollment_id,
        amount=data.amount,
        payment_method=data.payment_method
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment

@router.put("/{payment_id}", response_model=PaymentResponse)
def update_payment(
    payment_id: int,
    data: PaymentUpdate,
    current_user: AdminDep, # assume only admin manages payment statuses
    db: Session = Depends(get_db)
):
    payment = db.query(Payment).get(payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    payment.status = data.status
    if data.transaction_id:
        payment.transaction_id = data.transaction_id
    if data.payment_method:
        payment.payment_method = data.payment_method

    db.commit()

    if payment.status == "success":
        enrollment = db.query(Enrollment).get(payment.enrollment_id)
        enrollment.status = "active"
        if enrollment.course and enrollment.course.whatsapp_group_link:
            enrollment.whatsapp_group_link = enrollment.course.whatsapp_group_link
        db.commit()
        
    db.refresh(payment)
    return payment
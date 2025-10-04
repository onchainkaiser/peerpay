from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.db import models
from app.db.database import get_db
from app.auth.routes import get_current_user
from . import schemas

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/", response_model=schemas.PaymentOut)
async def create_payment(payment: schemas.PaymentCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if current_user.id == payment.receiver_id:
        raise HTTPException(status_code=400, detail="Cannot send payment to yourself")

    new_payment = models.Payment(
        sender_id=current_user.id,
        receiver_id=payment.receiver_id,
        amount=payment.amount,
        description=payment.description
    )
    db.add(new_payment)
    await db.commit()
    await db.refresh(new_payment)
    return new_payment

@router.get("/", response_model=list[schemas.PaymentOut])
async def list_my_payments(db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    result = await db.execute(
        select(models.Payment).where(
            (models.Payment.sender_id == current_user.id) |
            (models.Payment.receiver_id == current_user.id)
        )
    )
    return result.scalars().all()

@router.put("/{payment_id}/confirm", response_model=schemas.PaymentOut)
async def confirm_payment(payment_id: int, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    result = await db.execute(select(models.Payment).where(models.Payment.id == payment_id))
    payment = result.scalar_one_or_none()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    if payment.receiver_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the receiver can confirm payment")
    
    if payment.status != models.PaymentStatus.pending:
        raise HTTPException(status_code=400, detail="Payment is not pending")

    payment.status = models.PaymentStatus.completed
    await db.commit()
    await db.refresh(payment)
    return payment


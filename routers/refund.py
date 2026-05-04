from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, main
from schemas import RefundRequest
from database import get_db

router = APIRouter(
    tags = ["Refunds"]
)

@router.post("/refund/create")
def create_refund(refund_data: RefundRequest, db: Session = Depends(get_db)):
    payment_record = db.query(models.Payment).filter(models.Payment.reference_number == refund_data.reference_number).first()
    if payment_record is None:
        raise HTTPException(status_code=400, detail="Payment not found")
    
    if payment_record.payment_status != "SUCCESS":
        raise HTTPException(status_code=400, detail="Cannot create refund for a failed/pending transaction")

    if refund_data.refund_amount > payment_record.amount:
        raise HTTPException(status_code=400, detail="Refund amount cannot be greater than the original payment amount")
    
    new_refund_ref = main.generate_ref_num(db)
    refund = models.Refund(
        payment_id = payment_record.id,
        refund_amount = refund_data.refund_amount,
        refund_reference = new_refund_ref
    )
    db.add(refund)
    db.commit()
    return {
        "status": "success",
        "message": "Refund initiated successfully",
        "refund_reference": new_refund_ref,
        "amount_refunded": refund_data.refund_amount
    }
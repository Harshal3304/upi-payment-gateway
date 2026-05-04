from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models
from database import get_db
from schemas import BankWebhookRequest,RefundWebhookRequest

router = APIRouter(
    tags = ["WebHooks"]
)

@router.post("/webhook/bank")
def bank_webhook(webhook_data:BankWebhookRequest, db:Session = Depends(get_db)):
    payment_record = db.query(models.Payment).filter(models.Payment.reference_number == webhook_data.reference_number).first()
    if payment_record is None:
        raise HTTPException(status_code=400, detail="Payment Not Found")
    payment_record.payment_status = webhook_data.status_from_bank
    db.commit()
    return {
        "status": "success",
        "message": "payment status updated successfully"
    }

@router.post("/webhook/refund")
def refund_webhook(webhook_data:RefundWebhookRequest, db:Session= Depends(get_db)):
    refund_record = db.query(models.Refund).filter(models.Refund.refund_reference == webhook_data.refund_reference).first()
    if refund_record is None:
        raise HTTPException(status_code = 404, detail = "Refund Record Not Found")

    refund_record.refund_status = webhook_data.refund_status_from_bank
    db.commit()
    return {
        "status": "success",
        "message": "Refund status updated successfully"
    }


from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db 
from schemas import PaymentRequest
import main, qrcode,io,base64, models

router =APIRouter(
    tags =["Payments"]
)

@router.post("/create-payment-intent")
def create_payment(request_data:PaymentRequest,db=Depends(get_db),merchant :models.Merchant =Depends(main.get_current_merchant)):
    print(f"Creating Bill for : {request_data.amount} {request_data.currency}")
    new_ref_num = main.generate_ref_num(db)
    new_payment = models.Payment(
        amount= request_data.amount,
        currency= request_data.currency,
        metadata_info = request_data.metadata_info,
        reference_number = new_ref_num,
        payment_method = request_data.payment_method,
        merchant_id = merchant.id
    )
    db.add(new_payment)
    db.commit()
    
    response = {
        "transaction_id": new_payment.id,
        "amount_to_pay": new_payment.amount,
        "currency": new_payment.currency,
        "reference_number": new_payment.reference_number,
        "payment_status": new_payment.payment_status,
        "payment_method": new_payment.payment_method
    }
    
    return response

@router.get("/payment/{ref_num}")
def get_payment_status(ref_num:str, db:Session = Depends(get_db),merchant: models.Merchant = Depends(main.get_current_merchant)):
    payment_record = db.query(models.Payment).filter(models.Payment.reference_number == ref_num, models.Payment.merchant_id == merchant.id).first()
    if payment_record is None:
        raise HTTPException(status_code = 404, detail = "Payment Not Found")

    return {
        "reference_number":payment_record.reference_number,
        "amount":payment_record.amount,
        "currency":payment_record.currency,
        "payment_status":payment_record.payment_status
    }

@router.get("/generate-qr/{reference_number}")
def generate_upi_qr(reference_number:str, db:Session =Depends(get_db), merchant:models.Merchant = Depends(main.get_current_merchant)):
    reference_number = reference_number
    payment_record = db.query(models.Payment).filter(models.Payment.reference_number == reference_number,models.Payment.merchant_id == merchant.id).first()
    if payment_record is None:
        raise HTTPException(status_code = 404, detail = "Payment Not Found")
    if payment_record.payment_status != "PENDING":
        raise HTTPException(status_code = 400, detail = "Payment is not in PENDING status")
    if payment_record.payment_method != "UPI":
        raise HTTPException(status_code =400, detail = "This payment method does not support QR Code")
    merchant_vpa = "test.gateway@okabcd"
    merchant_name = "Test Gateway"
    formatted_amount = f"{payment_record.amount:.2f}"
    upi_string = f"upi://pay?pa={merchant_vpa}&pn={merchant_name}&tr={payment_record.reference_number}&am={formatted_amount}&cu={payment_record.currency}" #NPCI STRING FORMAT

    qr = qrcode.QRCode(
        version=1,
        box_size= 10,
        border= 5
    )
    qr.add_data(upi_string)
    qr.make(fit=True)

    img =qr.make_image(fill_color= "black", back_color= "white")
    buffered =io.BytesIO()
    img.save(buffered,format="PNG")
    return {
        "payment_reference": payment_record.reference_number,
        "amount": payment_record.amount,
        "currency": payment_record.currency,
        "upi_string": upi_string,
        "qr_code_base64": base64.b64encode(buffered.getvalue()).decode("utf-8")
    }

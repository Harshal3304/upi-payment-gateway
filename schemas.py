from pydantic import BaseModel, Field, model_validator
from typing import Dict,Optional,Literal

class PaymentRequest(BaseModel):
    amount:float= Field(..., gt=0,description="Amount should be greater than 0")
    currency:str
    metadata_info:Optional[Dict[str,str]]= None
    payment_method: str = "UPI"


class BankWebhookRequest(BaseModel):
    reference_number:str
    status_from_bank:str

class RefundRequest(BaseModel):
    reference_number:str
    refund_amount:float

class RefundWebhookRequest(BaseModel):
    refund_reference:str
    refund_status_from_bank:str

class MerchantCreate(BaseModel):
    company_code:str


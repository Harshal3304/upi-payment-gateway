from fastapi import APIRouter, Depends, HTTPException 
from sqlalchemy.orm import Session
import  models,secrets
from schemas import MerchantCreate
from database import get_db


router = APIRouter(
    tags=["Merchant Admin"]
) 


@router.post("/merchant/register")
def register_merchant(merchant_data:MerchantCreate,db:Session =Depends(get_db)):
    new_api_key = f"sk_test_{secrets.token_hex(16)}"
    new_merchant = models.Merchant(
        company_code =merchant_data.company_code,
        api_secret_key= new_api_key
    )
    db.add(new_merchant)
    db.commit()
    return {
        "status": "success",
        "message": "Merchant registered successfully",
        "company_code": new_merchant.company_code,
        "api_secret_key": new_merchant.api_secret_key
    }

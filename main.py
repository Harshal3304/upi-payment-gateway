from fastapi import FastAPI,Depends,HTTPException, Security
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session
from database import engine,get_db
import models,random,string


app= FastAPI()
models.Base.metadata.create_all(bind=engine)
api_key_header_scheme = APIKeyHeader(name = 'x-api-key', auto_error=False)


def generate_ref_num(db: Session) -> str:
    while True:
        ref_num = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        candidate = f"REF-{ref_num}"
        exists = db.query(models.Payment).filter(models.Payment.reference_number == candidate).first()
        if not exists:
            return candidate

def get_current_merchant(api_key:str = Security(api_key_header_scheme),db:Session = Depends(get_db)):
    if not api_key:
        raise HTTPException(status_code =401, detail= "API Key is missing from header")
    merchant = db.query(models.Merchant).filter(models.Merchant.api_secret_key==api_key).first()
    if merchant is None:
        raise HTTPException(status_code =401, detail = "Invalid API Key")
    return merchant

from routers import payment,merchant,webhook,refund
app.include_router(merchant.router)
app.include_router(payment.router)
app.include_router(webhook.router)
app.include_router(refund.router)


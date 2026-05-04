from sqlalchemy import ForeignKey
from sqlalchemy import Column, String, Float, JSON,Integer
from database import Base
import uuid

class Payment(Base):
    __tablename__= "payments" #table name in db
    id= Column(String, primary_key=True, index= True, default=lambda:str(uuid.uuid4()))
    amount= Column(Float, nullable=False)
    currency= Column(String, nullable=False)
    payment_status= Column(String, default="PENDING")
    metadata_info= Column(JSON, nullable=True)
    reference_number = Column(String, unique=True, index=True)
    payment_method =Column(String, nullable=False, default="UPI")
    merchant_id = Column(String, ForeignKey("merchants.id"),nullable=False)


class Refund(Base):
    __tablename__ = "refunds" 
    id = Column(String, primary_key =True, index= True, default = lambda:str(uuid.uuid4()))
    payment_id = Column(String,ForeignKey("payments.id"), nullable=False)
    refund_amount =Column(Float, nullable=False)
    refund_status = Column(String, default= "PENDING")
    refund_reference = Column(String, unique=True,index=True)


class Merchant(Base):
    __tablename__= "merchants"
    id = Column(String, primary_key=True, index=True,default=lambda:str(uuid.uuid4()))
    company_code = Column(String, nullable= False)
    api_secret_key= Column(String, nullable=False, unique=True, index=True)
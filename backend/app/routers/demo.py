
from fastapi import APIRouter, Depends
from ..db import get_db
from sqlalchemy.orm import Session
from .. import models
router = APIRouter()
@router.get('/billing-customers')
def list_customers(db: Session = Depends(get_db)):
    return db.query(models.BillingCustomer).all()

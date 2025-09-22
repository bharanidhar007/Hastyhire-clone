
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from ..db import get_db
from sqlalchemy.orm import Session
from .. import models
from ..core import security
router = APIRouter()
class Reg(BaseModel):
    email: EmailStr
    password: str
@router.post('/register')
def register(u: Reg, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email==u.email).first()
    if existing: raise HTTPException(400,'already registered')
    user = models.User(email=u.email, hashed_password=security.get_password_hash(u.password))
    db.add(user); db.commit(); db.refresh(user)
    return {'id': user.id, 'email': user.email}

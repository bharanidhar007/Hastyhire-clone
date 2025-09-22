
from fastapi import APIRouter, Depends
from ..db import get_db
from sqlalchemy.orm import Session
from .. import models
router = APIRouter()
@router.post('/')
def create_job(title: str, description: str, db: Session = Depends(get_db)):
    j = models.Job(title=title, description=description)
    db.add(j); db.commit(); db.refresh(j)
    return {'id':j.id, 'title':j.title, 'description':j.description}
@router.get('/')
def list_jobs(db: Session = Depends(get_db)):
    return db.query(models.Job).all()

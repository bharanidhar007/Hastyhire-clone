
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, BackgroundTasks
from ..db import get_db
from sqlalchemy.orm import Session
from .. import models
import os, uuid, datetime
from ..worker.tasks import process_interview_media
router = APIRouter()
UPLOAD_DIR='/tmp/hasty_media'
os.makedirs(UPLOAD_DIR, exist_ok=True)
@router.post('/start')
def start_interview(job_id: int, candidate_email: str = None, db: Session = Depends(get_db)):
    s = models.InterviewSession(job_id=job_id, candidate_email=candidate_email, status='running', started_at=datetime.datetime.utcnow())
    db.add(s); db.commit(); db.refresh(s)
    return {'interview_id': s.id}
@router.post('/{interview_id}/upload')
async def upload(interview_id: int, file: UploadFile = File(...), db: Session = Depends(get_db), background_tasks: BackgroundTasks = None):
    s = db.query(models.InterviewSession).filter(models.InterviewSession.id==interview_id).first()
    if not s: raise HTTPException(404,'not found')
    ext = os.path.splitext(file.filename)[1]
    name = f'{uuid.uuid4().hex}{ext}'
    path = os.path.join(UPLOAD_DIR, name)
    with open(path,'wb') as f: f.write(await file.read())
    s.recording_path = path; s.status='uploaded'; s.ended_at = datetime.datetime.utcnow(); db.commit()
    # enqueue background processing (transcription, llm scoring) - stub
    try:
        process_interview_media.delay(interview_id, path)
    except Exception:
        pass
    return {'path': path}
@router.get('/{interview_id}/playback')
def playback(interview_id: int, db: Session = Depends(get_db)):
    s = db.query(models.InterviewSession).filter(models.InterviewSession.id==interview_id).first()
    if not s or not s.recording_path: raise HTTPException(404,'no recording')
    return {'path': s.recording_path}


from fastapi import APIRouter, UploadFile, File
import os, uuid
router = APIRouter()
UPLOAD_DIR='/tmp/hasty_media'
os.makedirs(UPLOAD_DIR, exist_ok=True)
@router.post('/upload')
async def upload(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename)[1]
    name = f'{uuid.uuid4().hex}{ext}'
    path = os.path.join(UPLOAD_DIR, name)
    with open(path,'wb') as f: f.write(await file.read())
    return {'path': path}

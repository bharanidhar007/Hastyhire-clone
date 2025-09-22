
from . import celery
def transcribe_stub(path):
    return 'transcript of ' + path
@celery.task
def process_interview_media(interview_id: int, media_path: str):
    print(f'Processing interview {interview_id}, media {media_path}')
    transcript = transcribe_stub(media_path)
    # stub LLM scoring
    result = {'score':80, 'summary':'Good response (stub)'}
    print('Result', result)
    return {'transcript': transcript, 'result': result}

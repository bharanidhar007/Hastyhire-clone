
from fastapi import APIRouter
import os, urllib.parse, requests
router = APIRouter()
@router.get('/greenhouse/connect')
def greenhouse_connect():
    client_id = os.getenv('GREENHOUSE_CLIENT_ID','replace')
    redirect_uri = os.getenv('GREENHOUSE_REDIRECT_URI','http://localhost:8000/api/integrations/greenhouse/callback')
    auth_url = f'https://app.greenhouse.io/oauth/authorize?client_id={client_id}&redirect_uri={urllib.parse.quote(redirect_uri)}&response_type=code'
    return {'auth_url': auth_url}
@router.get('/greenhouse/callback')
def greenhouse_callback(code: str = ''):
    # Exchange code for token -- placeholder endpoint & flow
    token_url = 'https://api.greenhouse.io/v1/partner_auth/oauth/token'
    client_id = os.getenv('GREENHOUSE_CLIENT_ID','')
    client_secret = os.getenv('GREENHOUSE_CLIENT_SECRET','')
    redirect_uri = os.getenv('GREENHOUSE_REDIRECT_URI','')
    try:
        r = requests.post(token_url, data={ 'grant_type':'authorization_code', 'code':code, 'redirect_uri': redirect_uri, 'client_id': client_id, 'client_secret': client_secret }, timeout=10)
        return {'status':'ok','response': r.json()}
    except Exception as e:
        return {'status':'error','error': str(e)}

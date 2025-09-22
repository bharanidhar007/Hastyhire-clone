
from fastapi import FastAPI
from .db import engine, Base
from .routers import auth, jobs, interviews, media, billing, integrations, demo
from fastapi.middleware.cors import CORSMiddleware
Base.metadata.create_all(bind=engine)
app = FastAPI(title="HastyHire Complete Backend")
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
app.include_router(auth.router, prefix='/api/auth', tags=['auth'])
app.include_router(jobs.router, prefix='/api/jobs', tags=['jobs'])
app.include_router(interviews.router, prefix='/api/interviews', tags=['interviews'])
app.include_router(media.router, prefix='/api/media', tags=['media'])
app.include_router(billing.router, prefix='/api/billing', tags=['billing'])
app.include_router(integrations.router, prefix='/api/integrations', tags=['integrations'])
app.include_router(demo.router, prefix='/api/demo', tags=['demo'])
@app.get('/')
def root(): return {'service':'hastyhire-complete-backend','status':'ok'}

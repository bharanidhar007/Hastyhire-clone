
from celery import Celery
import os
redis_url = os.getenv('REDIS_URL', 'redis://redis:6379/0')
celery = Celery('hastyhire', broker=redis_url, backend=redis_url)
celery.conf.task_routes = {'app.worker.tasks.*': {'queue': 'default'}}

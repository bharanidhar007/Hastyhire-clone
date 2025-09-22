
FROM python:3.11-slim
WORKDIR /usr/src/app
COPY ./requirements.txt /usr/src/app/requirements.txt
RUN apt-get update && apt-get install -y build-essential libpq-dev &&     pip install --upgrade pip && pip install -r /usr/src/app/requirements.txt && apt-get clean && rm -rf /var/lib/apt/lists/*
COPY . /usr/src/app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
COPY wheels/ /wheels/

RUN pip install --no-cache-dir --no-index --find-links=/wheels -r requirements.txt

COPY check.py .
COPY sites.txt .

RUN mkdir -p /app/results

CMD ["python", "check.py"]
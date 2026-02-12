FROM python:3.11-slim

WORKDIR /app

COPY consumer/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY ./consumer ./

EXPOSE 8000

CMD ["python", "app/main.py"]
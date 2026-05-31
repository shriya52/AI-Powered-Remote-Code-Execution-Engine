FROM python:3.12-slim

RUN useradd -m sandbox

WORKDIR /app

COPY app.py .

USER sandbox

CMD ["python", "app.py"]
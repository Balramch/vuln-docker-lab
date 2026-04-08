FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install flask

# 🚨 BAD: Running as root
USER root

CMD ["python", "app.py"]

FROM python:3.13-slim
RUN pip install --no-cache-dir paho-mqtt==2.1.0
WORKDIR /app
COPY cartes.py ./
CMD ["python", "-u", "cartes.py"]

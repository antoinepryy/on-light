FROM python:3.13-slim
RUN pip install --no-cache-dir paho-mqtt==2.1.0
WORKDIR /app
COPY server.py index.html ./
EXPOSE 8000
CMD ["python", "-u", "server.py"]

FROM python:3-alpine
WORKDIR /app
COPY server.py index.html .
CMD ["python3", "server.py"]





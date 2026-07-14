FROM python:3.13-slim@sha256:84a57da03fbb4a77e8769a3d5b692ee8f1d43a319eb6eee7c2e0b39caf406bb8

RUN pip install --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir . && \
    mkdir -p /app/data

ENV PYTHONUNBUFFERED=1

EXPOSE 8000

CMD ["python", "-m", "skudiscern.api.server"]

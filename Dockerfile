FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["sh", "-c", "PORT_NUM=${PORT:-8000}; case \"$PORT_NUM\" in ''|*[!0-9]*) PORT_NUM=8000;; esac; exec uvicorn app.main:app --host 0.0.0.0 --port \"$PORT_NUM\""]

FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY OCPP.py regler.py charging_sessions.py client.py check_openems.py ./

EXPOSE 9000 8081

CMD ["python", "-u", "OCPP.py"]

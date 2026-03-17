FROM python:3.11-slim AS base
WORKDIR /app

FROM base AS prod
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

COPY start.sh .
RUN chmod +x ./start.sh

CMD ["./start.sh"]

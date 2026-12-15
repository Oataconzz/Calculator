FROM python:3.11-slim

WORKDIR /app

COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY data/ ./data/

CMD ["python", "batch_runner.py", "data/normal.csv", "results.csv"]
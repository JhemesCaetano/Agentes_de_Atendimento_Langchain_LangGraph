FROM python:3.10-slim
WORKDIR /app
RUN pip install --no-cache-dir "fastapi[all]"
COPY services/mock_offers/server.py .
EXPOSE 9000
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "9000"]
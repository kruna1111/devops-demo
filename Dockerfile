FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ARG BUILD_NUMBER=local
ENV BUILD_NUMBER=$BUILD_NUMBER
EXPOSE 5000
CMD ["python", "app.py"]

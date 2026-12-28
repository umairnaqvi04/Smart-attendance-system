# Camera-free demo image, also used for Hugging Face Spaces (see DEPLOYMENT.md)
FROM python:3.12-slim

WORKDIR /app
COPY packages.txt requirements.txt ./
RUN apt-get update \
    && xargs apt-get install -y --no-install-recommends < packages.txt \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN useradd --uid 1000 --create-home app && mkdir -p data && chown app data
USER app

ENV APP_MODE=cloud
EXPOSE 8501
CMD ["streamlit", "run", "main.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]

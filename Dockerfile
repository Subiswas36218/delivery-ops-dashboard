FROM python:3.10

WORKDIR /app
COPY . .

# ✅ Upgrade pip + increase timeout + no cache
RUN pip install --upgrade pip && \
    pip install --default-timeout=100 --no-cache-dir -r requirements.txt

CMD ["streamlit", "run", "dashboard/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
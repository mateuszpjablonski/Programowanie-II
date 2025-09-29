# 1. Używamy oficjalnego obrazu Pythona
FROM python:3.11-slim

# 2. Ustaw katalog roboczy
WORKDIR /app

# 3. Skopiuj pliki projektu do obrazu
COPY . /app

# 4. Zainstaluj zależności
RUN pip install --no-cache-dir -r requirements.txt

# 5. Uruchom aplikację Streamlit (port 8501)
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

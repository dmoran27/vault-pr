# 1. Usamos una versión "slim" para reducir el tamaño de la imagen
FROM python:3.12-slim

# 2. Evita que Python genere archivos .pyc
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Instalamos dependencias del sistema para el OCR (Tesseract)
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libtesseract-dev \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 4. Instalamos las dependencias de Python
COPY ./services/ai-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiamos el código fuente del microservicio
COPY . .

# 6. Exponemos el puerto
EXPOSE 8080

# 7. Ejecutamos FastAPI con Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
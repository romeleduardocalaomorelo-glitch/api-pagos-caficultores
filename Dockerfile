# Usar una versión ligera de Python como base
FROM python:3.9-slim

# Crear la carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiar el archivo de requerimientos
COPY requirements.txt .

# Instalar las librerías
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código (tu main.py)
COPY . .

# Indicar que el contenedor usará el puerto 8000 internamente
EXPOSE 8000

# Comando para encender el servidor cuando el contenedor inicie
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
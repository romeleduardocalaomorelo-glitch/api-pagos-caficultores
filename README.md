# Microservicio de Pagos - Asociación de Caficultores

## Descripción
API REST desarrollada con FastAPI para automatizar el cálculo del pago semanal de recolectores de café, aplicando bonificaciones por rendimiento.

## Despliegue con Docker
Para ejecutar este proyecto en cualquier servidor, utiliza los siguientes comandos:
1. Construir la imagen: `docker build -t api-pagos-cafe .`
2. Ejecutar contenedor: `docker run -p 9050:8000 api-pagos-cafe`
# Image de base Python légère
FROM python:3.11-slim

WORKDIR /app
COPY . .

# Installation des dépendances (uvicorn est nécessaire pour lancer FastAPI)
RUN pip install --no-cache-dir fastapi loguru uvicorn

# Commande de lancement
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
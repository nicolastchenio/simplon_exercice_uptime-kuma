from fastapi import FastAPI
from loguru import logger

import sys

logger.remove()
logger.add(sys.stdout, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{message}</cyan>", colorize=True)

app = FastAPI()
@app.get("/")
async def root():
    logger.info("route main")
    return {"message":"main de l'api"}

@app.get("/health")
async def health_check():
    logger.debug("Sonde uptime kuma")
    return {"status":"ok", "message":"ok"}
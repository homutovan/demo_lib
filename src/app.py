from fastapi import FastAPI, Depends

from src import models
from src.database import engine
from src.api.root import router
from src.config import settings

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.SERVICE_NAME,
    version=settings.SERVICE_VERSION,
    )

app.include_router(router)

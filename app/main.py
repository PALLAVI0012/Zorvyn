from fastapi import FastAPI
from .database import engine, Base
from .routes.transactions import router as transaction_router
from .routes.analytics import router as analytics_router
import logging

logging.basicConfig(level=logging.INFO)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracking System")

app.include_router(transaction_router, prefix="/api")
app.include_router(analytics_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Finance Tracking API", "docs": "/docs", "version": "1.0"}
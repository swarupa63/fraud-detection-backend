from fastapi import FastAPI
from db.database import engine, Base
import models.transaction

from routes.transaction import router

app = FastAPI()

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

# Home API
@app.get("/")
def home():
    return {"message": "Home!"}

# IMPORTANT: include router
app.include_router(router, prefix="/api", tags=["Transaction"])
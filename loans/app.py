"""HTTP entry point of the lending desk service."""
from fastapi import FastAPI

from loans.api import router as loans_router

app = FastAPI(title="Wrenfold Loans")
app.include_router(loans_router, prefix="/loans")

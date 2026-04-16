from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import database
import models

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="IFWIS API", description="Immigration Forensic Web Intelligence System API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "IFWIS Backend is running"}

from routers import search, forensics, report

# TODO: Add API routers for dashboard
app.include_router(search.router)
app.include_router(forensics.router)
app.include_router(report.router)

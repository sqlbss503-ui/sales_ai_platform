from fastapi import FastAPI
from app.api import dashboard

app = FastAPI(title="Sales AI Platform")

# إضافة الrouters
app.include_router(dashboard.router)
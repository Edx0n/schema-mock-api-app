from fastapi import FastAPI
from app.routers import schema_router

app = FastAPI(title="Schema Mock API", description="Generate and manage mock API schemas and records.")

app.include_router(schema_router, prefix="/api/schemas", tags=["schemas"])

@app.get("/")
def root():
    return {"message": "Welcome to Schema Mock API. Visit /docs for API documentation."}

from fastapi import FastAPI

from app.api.v1.endpoints import (
    auth,
    projects,
    fields,
    api_keys,
    readings
)


# Initialize FastAPI application
app = FastAPI(
    title="KL SAT IoT Platform",
    description="IoT project and sensor data management API",
    version="1.0.0"
)


# Register API routers
app.include_router(auth.router, prefix="/api/v1")
app.include_router(projects.router, prefix="/api/v1")
app.include_router(fields.router, prefix="/api/v1")
app.include_router(api_keys.router, prefix="/api/v1")
app.include_router(readings.router, prefix="/api/v1")


# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}

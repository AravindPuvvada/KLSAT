from fastapi.middleware.cors import CORSMiddleware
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

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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

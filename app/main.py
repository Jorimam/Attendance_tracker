from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth_router, admin_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="A comprehensive attendance tracking system with student registration and admin management"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(admin_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Attendance Tracker API",
        "version": settings.VERSION,
        "docs": "/docs",
        "admin_docs": "/redoc"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}

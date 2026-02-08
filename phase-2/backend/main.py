"""FastAPI Backend for Todo Application - Phase II

This is the main entry point for the FastAPI backend.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Create FastAPI app
app = FastAPI(
    title="Todo API",
    description="RESTful API for Todo Application - Phase II",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
# TODO: Update origins for production
origins = [
    "http://localhost:3000",  # Next.js development server
    "http://localhost:3001",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/")
async def root():
    """Root endpoint - health check"""
    return {
        "status": "ok",
        "message": "Todo API is running",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "todo-api"
    }

# TODO: Import and include routers
# from app.routes import auth, tasks
# app.include_router(auth.router)
# app.include_router(tasks.router)

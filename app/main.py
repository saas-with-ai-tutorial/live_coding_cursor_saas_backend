from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import health, todos

app = FastAPI(
    title="Todo SaaS Backend API",
    description="Backend API for centralizing todos across multiple channels",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Next.js default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["health"])
app.include_router(todos.router, tags=["todos"])


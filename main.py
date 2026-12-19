from fastapi import FastAPI
from contextlib import asynccontextmanager

from database import create_db_and_tables
from routes.ticketRoutes import ticketRouter as ticket_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create the database tables when the application starts
    create_db_and_tables()
    print("Database tables created successfully.")
    yield
    # Perform any cleanup tasks here if needed
    print("Cleaning up...")

app = FastAPI(
    lifespan=lifespan,

    title="Ticket CRUD API",
    description="This is a simple CRUD API for managing tickets.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


app.include_router(ticket_router)

@app.get("/healthz")
def health_check():
    return {
        "project": "Ticket CRUD API",
        "status": "healthy",
        "message": "The API is running smoothly."
    }
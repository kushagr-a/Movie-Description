from sqlmodel import SQLModel, Session, create_engine
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the database URL from the environment variables
DATABASE_URL = os.getenv("DATABASE_URL")

# Create the database engine
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Set to True for debugging purposes, logs SQL statements
)

# create the database tables based on the models defined in models.py
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# create a session to interact with the database
def get_session():
    with Session(engine) as session:
        yield session
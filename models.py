from enum import Enum
from datetime import datetime, timezone
from typing import Optional
from pydantic import field_validator
from sqlmodel import SQLModel, Field

# Enum for the Genere field
class Genre(str, Enum):
    ACTION = "action"
    COMEDY = "comedy"
    DRAMA = "drama"
    HORROR = "horror"
    SCIFI = "sci-fi"

# Enum for the BoxOfficeHitOrFlop field
class BoxOfficeHitOrFlop(str, Enum):
    HIT = "hit"
    FLOP = "flop"
    DISASTER = "disaster"
    BLOCKBUSTER = "blockbuster"



# main model those exact look like the table in the database
class Ticket(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title:str = Field(max_length=25)
    description:str = Field(max_length=100)
    directorName: str = Field(max_length=25)
    genere: Genre 
    releaseYear: int
    actorName: str = Field(max_length=100)
    filmRating: int = Field(ge=1, le=5)  # Assuming film rating is between 1 and 5
    boxOfficeCollection: float
    boxOfficeHitOrFlop: BoxOfficeHitOrFlop
    budgetOfFilm: float
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# custom error message handling if user sends an invalid genre
@field_validator("genere", mode="before")
@classmethod
def validate_genre(cls, value):
    # loop through the Genre enum to check if the value is valid
    genere_value = [genre.value for genre in Genre] # list of valid genre values using list comprehension
    if value not in genere_value:
        raise ValueError(f"Invalid genre. Allowed values are: {', '.join(genere_value)}")
    return value

# custom error message handling if user sends an invalid boxOfficeHitOrFlop
@field_validator("boxOfficeHitOrFlop", mode="before")
@classmethod
def validate_box_office_hit_or_flop(cls, value):
    # loop through the BoxOfficeHitOrFlop enum to check if the value is valid
    box_office_value = [box_office.value for box_office in BoxOfficeHitOrFlop] # list of valid box office values using list comprehension
    if value not in box_office_value:
        raise ValueError(f"Invalid box office status. Allowed values are: {', '.join(box_office_value)}")
    return value


# this model is used for creating new tickets 
class TicketCreate(SQLModel):
    title:str = Field(max_length=25)
    description:str = Field(max_length=100)
    directorName: str = Field(max_length=25)
    genere: Genre 
    releaseYear: int
    actorName: str = Field(max_length=100)
    filmRating: int = Field(ge=1, le=5)  # Assuming film rating is between 1 and 5
    boxOfficeCollection: float
    boxOfficeHitOrFlop: BoxOfficeHitOrFlop
    budgetOfFilm: float

# this model is used for reading
class TicketRead(SQLModel):
    id: int
    title:str = Field(max_length=25)
    description:str = Field(max_length=100)
    directorName: str = Field(max_length=25)
    genere: Genre 
    releaseYear: int
    actorName: str = Field(max_length=100)
    filmRating: int = Field(ge=1, le=5)  # Assuming film rating is between 1 and 5
    boxOfficeCollection: float
    boxOfficeHitOrFlop: BoxOfficeHitOrFlop
    budgetOfFilm: float
    created_at: datetime

# this model is used for updating existing tickets, all fields are optional to allow partial updates
class TicketUpdate(SQLModel):
    title: Optional[str] = Field(default=None, max_length=25)
    description: Optional[str] = Field(default=None, max_length=100)
    directorName: Optional[str] = Field(default=None, max_length=25)
    genere: Optional[Genre] = None
    releaseYear: Optional[int] = None
    actorName: Optional[str] = Field(default=None, max_length=100)
    filmRating: Optional[int] = Field(default=None, ge=1, le=5)  # Assuming film rating is between 1 and 5
    boxOfficeCollection: Optional[float] = None
    boxOfficeHitOrFlop: Optional[BoxOfficeHitOrFlop] = None
    budgetOfFilm: Optional[float] = None
    
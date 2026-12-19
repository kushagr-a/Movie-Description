from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from database import get_session
from models import Ticket, TicketCreate, TicketRead, TicketUpdate

ticketRouter = APIRouter(
    prefix="/api/tickets",
    tags=["Tickets"],
)

# From here we are creating roting endpoints for CRUD applications

# Create a new ticket
@ticketRouter.post("/createTicket", response_model=TicketRead)
def create_ticket(ticket: TicketCreate, session: Session = Depends(get_session)):
    """Create a new ticket in the database."""

    try:
        new_ticket = Ticket(**ticket.model_dump())
        session.add(new_ticket)
        session.commit()
        session.refresh(new_ticket)
        return new_ticket
    except Exception as e:
        print(f"Error creating ticket: {e}")
        session.rollback()

        raise HTTPException(
            status_code=500, 
            detail="Failed to create ticket."
            )

# Read all tickets
@ticketRouter.get("/getAllTickets", response_model=list[TicketRead])
def get_all_tickets(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of records to return"),
    session: Session = Depends(get_session)
    ):
    """Retrieve all tickets from the database."""

    try:
        if limit > 20:
            raise HTTPException(
                status_code=400, 
                detail="Limit cannot exceed 20."
                )

        # if list is empty then return a message
        if session.query(Ticket).count() == 0:

            raise HTTPException(
                status_code=404, 
                detail="No tickets found in the database."
                )

        tickets = session.query(Ticket).offset(skip).limit(limit).all()
        return tickets
    except Exception as e:
        print(f"Error retrieving tickets: {e}")
        raise HTTPException(
            status_code=500, 
            detail="Failed to retrieve tickets."
            )
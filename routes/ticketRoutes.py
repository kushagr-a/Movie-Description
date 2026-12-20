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

# Read a ticket by ID
@ticketRouter.get("/getTicketById", response_model=TicketRead)
def get_ticket_by_id(ticket_id: int = Query(..., description= "ID of the ticket to retrieve"), session: Session = Depends(get_session)):
    """Retrieve a ticket by its ID from the database."""

    try:
        ticket = session.get(Ticket, ticket_id)
        if not ticket:
            raise HTTPException(
                status_code=404, 
                detail=f"Ticket with ID {ticket_id} not found."
                )
        return ticket
    except Exception as e:
        print(f"Error retrieving ticket by ID: {e}")
        raise HTTPException(
            status_code=500, 
            detail="Failed to retrieve ticket by ID."
            )

# Update a ticket by ID
@ticketRouter.patch("/updateTicket", response_model=TicketRead)
def update_ticket(ticket_id: int = Query(..., description = "The ID of the ticket to update"), 
                  ticket_data: TicketUpdate = ...,
                  session: Session = Depends(get_session)
                  ):
    """Update a ticket by its ID in the database."""

    try:
        ticket = session.get(Ticket, ticket_id)
        if not ticket:
            raise HTTPException(
                status_code=404, 
                detail=f"Ticket with ID {ticket_id} not found."
                )

        # Update the ticket fields here (you can customize this part based on your requirements)
        # For example, you can update the title and description
        ticket.title = ticket_data.title
        ticket.description = ticket_data.description

        session.add(ticket)
        session.commit()
        session.refresh(ticket)
        return ticket
    except Exception as e:
        print(f"Error updating ticket: {e}")
        session.rollback()
        raise HTTPException(
            status_code=500, 
            detail="Failed to update ticket."
            )

# Delete a ticket by ID
@ticketRouter.delete("/deleteTicket")
def delete_ticket(ticket_id: int = Query(..., description = "The ID of the ticket to delete"), session: Session = Depends(get_session)):
    """Delete a ticket by its ID from the database."""

    try:
        ticket = session.get(Ticket, ticket_id)
        if not ticket:
            raise HTTPException(
                status_code=404, 
                detail=f"Ticket with ID {ticket_id} not found."
                )

        session.delete(ticket)
        session.commit()
        return {"message": f"Ticket with ID {ticket_id} has been deleted."}
    except Exception as e:
        print(f"Error deleting ticket: {e}")
        session.rollback()
        raise HTTPException(
            status_code=500, 
            detail="Failed to delete ticket."
            )

# All Delete tickets endpoint
@ticketRouter.delete("/deleteAllTickets")
def delete_all_tickets(session: Session = Depends(get_session)):
    """Delete all tickets from the database."""

    try:
        deleted_count = session.query(Ticket).delete()
        session.commit()
        return {"message": f"All tickets have been deleted. Total deleted: {deleted_count}"}
    except Exception as e:
        print(f"Error deleting all tickets: {e}")
        session.rollback()
        raise HTTPException(
            status_code=500, 
            detail="Failed to delete all tickets."
            )
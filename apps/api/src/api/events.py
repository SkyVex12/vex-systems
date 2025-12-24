from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.deps import get_db
from ..db.models import Event
from ..schemas.events import EventIn, EventOut

router = APIRouter(prefix="/v1/events", tags=["events"])

@router.post("", response_model=EventOut)
def ingest_event(body: EventIn, db: Session = Depends(get_db)):
    # idempotent insert
    existing = db.query(Event).filter(Event.id == body.id).first()
    if existing:
        return EventOut(id=existing.id)
    ev = Event(id=body.id, type=body.type, session_id=body.session_id, payload=body.payload)
    db.add(ev)
    db.commit()
    return EventOut(id=ev.id)

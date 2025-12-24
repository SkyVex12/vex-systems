from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db.deps import get_db
from ..db.models import Lead
from ..schemas.leads import LeadUpsertIn, LeadOut

router = APIRouter(prefix="/v1/leads", tags=["leads"])

@router.post("/upsert", response_model=LeadOut)
def upsert_lead(body: LeadUpsertIn, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.email == str(body.email)).first()
    if lead is None:
        lead = Lead(
            email=str(body.email),
            name=body.name,
            company=body.company,
            source=body.source,
            meta=body.meta,
            status="new",
        )
        db.add(lead)
        db.commit()
        db.refresh(lead)
        return LeadOut(
            id=lead.id,
            email=lead.email,
            name=lead.name,
            company=lead.company,
            source=lead.source,
            status=lead.status,
        )

    # update
    if body.name is not None:
        lead.name = body.name
    if body.company is not None:
        lead.company = body.company
    if body.source is not None:
        lead.source = body.source
    lead.meta = {**(lead.meta or {}), **(body.meta or {})}
    db.commit()
    db.refresh(lead)
    return LeadOut(
        id=lead.id,
        email=lead.email,
        name=lead.name,
        company=lead.company,
        source=lead.source,
        status=lead.status,
    )

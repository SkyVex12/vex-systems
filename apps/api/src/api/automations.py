from fastapi import APIRouter, Request, Header, HTTPException, Depends
from sqlalchemy.orm import Session
from ..settings import settings
from ..services.security import hmac_sha256_hex, constant_time_equals
from ..db.deps import get_db
from ..db.models import AutomationRun

router = APIRouter(prefix="/v1/automations", tags=["automations"])

@router.post("/callback")
async def automation_callback(
    request: Request,
    x_signature: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    raw = await request.body()
    if settings.webhook_shared_secret and x_signature:
        expected = hmac_sha256_hex(settings.webhook_shared_secret, raw)
        if not constant_time_equals(expected, x_signature):
            raise HTTPException(status_code=401, detail="Invalid signature")

    payload = await request.json()
    run = AutomationRun(
        workflow=payload.get("workflow", "unknown"),
        status=payload.get("status", "success"),
        error=payload.get("error"),
        input_payload=payload.get("input", {}) or {},
        output_payload=payload.get("output", {}) or {},
    )
    db.add(run)
    db.commit()
    return {"ok": True}

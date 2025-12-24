from fastapi import APIRouter
from ..schemas.resume import TrialRequest, TrialResponse
from ..domain.resume_engine import process_person_data, render_resume_html, render_resume_text

router = APIRouter(prefix="/v1/resume", tags=["resume"])

@router.post("/trial", response_model=TrialResponse)
def trial(req: TrialRequest):
    person = req.person
    position_data = req.positionData
    pdata = process_person_data(position_data)
    return TrialResponse(
        resume_html=render_resume_html(person, pdata),
        resume_text=render_resume_text(person, pdata),
    )

# Backwards compatibility (old path used by web app)
legacy_router = APIRouter(tags=["legacy"])
@legacy_router.post("/trial", response_model=TrialResponse)
def trial_legacy(req: TrialRequest):
    return trial(req)

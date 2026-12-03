from fastapi import APIRouter
from app.models.schemas import DiagnosticRequest, DiagnosticResponse, ExecuteFixRequest, ExecuteFixResponse
from app.services.diagnostic_engine import run_diagnosis, execute_approved_fix

router = APIRouter()

@router.post("/diagnose", response_model=DiagnosticResponse)
def diagnose_campaign_issue(payload: DiagnosticRequest):
    return run_diagnosis(payload)

@router.post("/execute-fix", response_model=ExecuteFixResponse)
def approve_and_execute_fix(payload: ExecuteFixRequest):
    return execute_approved_fix(payload.account_id, payload.action_id, payload.approved_by)

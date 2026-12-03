from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class SupportTier(str, Enum):
    SELF_SERVICE = "SELF_SERVICE"
    SELF_HEAL = "SELF_HEAL"
    AGENT_ASSISTED = "AGENT_ASSISTED"

class DiagnosticRequest(BaseModel):
    account_id: str = Field(..., example="707-808-9090")
    reported_issue: str = Field(..., example="My campaigns are not delivering as expected and conversions dropped.")

class SignalEvidence(BaseModel):
    source: str
    status: str
    finding: str
    severity: str  # INFO, WARNING, CRITICAL

class ProposedAction(BaseModel):
    action_id: str
    title: str
    description: str
    expected_impact: str
    risk_level: str
    guardrails: List[str]
    requires_approval: bool = True

class EscalationPacket(BaseModel):
    case_id: str
    account_id: str
    summary: str
    cross_product_impact: List[str]
    evidence_collected: List[SignalEvidence]
    actions_attempted: List[str]
    outstanding_questions: List[str]

class DiagnosticResponse(BaseModel):
    account_id: str
    tier: SupportTier
    confidence: str
    root_cause_explanation: str
    is_cross_campaign: bool
    signals: List[SignalEvidence]
    proposed_action: Optional[ProposedAction] = None
    escalation_packet: Optional[EscalationPacket] = None

class ExecuteFixRequest(BaseModel):
    account_id: str
    action_id: str
    approved_by: str = "advertiser_admin"

class ExecuteFixResponse(BaseModel):
    action_id: str
    execution_status: str
    post_action_verified: bool
    verification_details: str
    audit_log_id: str

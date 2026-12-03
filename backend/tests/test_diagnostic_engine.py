from app.models.schemas import DiagnosticRequest, SupportTier
from app.services.diagnostic_engine import run_diagnosis, execute_approved_fix

def test_tier_1_self_service():
    res = run_diagnosis(DiagnosticRequest(account_id="101-202-3030", reported_issue="Search campaign not serving"))
    assert res.tier == SupportTier.SELF_SERVICE
    assert res.proposed_action is not None

def test_tier_2_self_heal():
    res = run_diagnosis(DiagnosticRequest(account_id="404-505-6060", reported_issue="Conversions dropped"))
    assert res.tier == SupportTier.SELF_HEAL
    assert "Guarded" in res.proposed_action.risk_level

def test_tier_3_agent_assisted():
    res = run_diagnosis(DiagnosticRequest(account_id="707-808-9090", reported_issue="Multi-product drop"))
    assert res.tier == SupportTier.AGENT_ASSISTED
    assert res.is_cross_campaign is True
    assert res.escalation_packet is not None

def test_post_action_verification():
    result = execute_approved_fix("101-202-3030", "fix_extend_end_date_01", "tester")
    assert result["post_action_verified"] is True

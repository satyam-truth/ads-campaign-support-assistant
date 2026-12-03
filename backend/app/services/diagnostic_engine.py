import uuid
from datetime import datetime
from app.models.schemas import (
    DiagnosticRequest, DiagnosticResponse, SupportTier,
    SignalEvidence, ProposedAction, EscalationPacket
)
from app.services.mock_ads_client import get_account_signals

def run_diagnosis(req: DiagnosticRequest) -> DiagnosticResponse:
    data = get_account_signals(req.account_id)
    signals = [SignalEvidence(**s) for s in data["signals"]]
    scenario_type = data["scenario_type"]

    # Tier 1: Self Service (e.g., Expired End Date / Accidental Pause)
    if scenario_type == "SELF_SERVICE_CONFIG":
        return DiagnosticResponse(
            account_id=req.account_id,
            tier=SupportTier.SELF_SERVICE,
            confidence="HIGH (95%)",
            root_cause_explanation=(
                "Search Campaign 'Brand_Exact_US' stopped serving because its scheduled end date "
                "passed yesterday. Billing and Policy checks are completely healthy, and no shared "
                "budgets are impacted."
            ),
            is_cross_campaign=False,
            signals=signals,
            proposed_action=ProposedAction(
                action_id="fix_extend_end_date_01",
                title="Remove Expired Campaign End Date",
                description="Set campaign end date to 'None (Ongoing)' so Brand_Exact_US can resume serving.",
                expected_impact="Restores ad serving eligibility within ~15 minutes.",
                risk_level="LOW",
                guardrails=[
                    "Single campaign scope verified (no shared budget dependencies)",
                    "Daily budget cap ($150/day) remains unchanged",
                    "Post-action serving check mandatory before closing"
                ]
            )
        )

    # Tier 2: Self Heal (e.g., Performance Decline due to overly restrictive Target ROAS)
    if scenario_type == "SELF_HEAL_PERF":
        return DiagnosticResponse(
            account_id=req.account_id,
            tier=SupportTier.SELF_HEAL,
            confidence="MEDIUM-HIGH (82%)",
            root_cause_explanation=(
                "Shopping Campaign 'Core_Catalog_Shopping' experienced a 32% week-over-week drop in conversions. "
                "Conversion tracking is firing normally, and billing/policy are clear. However, auction-time "
                "eligibility dropped due to a 420% Target ROAS constraint following rising category CPCs."
            ),
            is_cross_campaign=False,
            signals=signals,
            proposed_action=ProposedAction(
                action_id="heal_relax_troas_02",
                title="Guarded Target ROAS Adjustment (-10%)",
                description="Adjust Target ROAS from 420% to 378% (within the 15% automated safety guardrail).",
                expected_impact="Hypothesis: Recovers ~18-25% lost impression share while preserving efficiency.",
                risk_level="LOW-MEDIUM (Guarded)",
                guardrails=[
                    "Adjustment bounded to max 10% change per 7-day window",
                    "Conversion tracking verified active within last 2 hours",
                    "Automatic rollback alert armed if CPA spikes >20%"
                ]
            )
        )

    # Tier 3: Agent Assisted (Complex Cross-Product + Shared Budget + Policy Restriction)
    return DiagnosticResponse(
        account_id=req.account_id,
        tier=SupportTier.AGENT_ASSISTED,
        confidence="MEDIUM (Cross-Product Dependencies Detected)",
        root_cause_explanation=(
            "Multiple signals are interacting across Search and Performance Max campaigns: "
            "(1) Both campaigns share 'Q4_Master_Shared_Budget' which is 100% depleted by 10:00 AM daily, "
            "(2) PMax asset group triggered a 'Limited - Financial Services Certification' policy flag, and "
            "(3) Portfolio Target CPA bidding is oscillating across both products. Automated edits are blocked "
            "to prevent cross-campaign blast radius."
        ),
        is_cross_campaign=True,
        signals=signals,
        escalation_packet=EscalationPacket(
            case_id=f"CASE-{uuid.uuid4().hex[:6].upper()}",
            account_id=req.account_id,
            summary="Cross-product delivery stall & conversion drop across Search + PMax sharing budget & policy constraints.",
            cross_product_impact=[
                "Search Campaign 'Search_Core_Leads' starved by shared budget depletion",
                "Performance Max 'PMax_Prospecting' limited by Financial Services policy flag",
                "Shared Portfolio Bid Strategy 'Portfolio_tCPA_Global' distorted by asymmetric volume drop"
            ],
            evidence_collected=signals,
            actions_attempted=[
                "Checked Campaign Status, Policy Check API, Performance Insights API, and Billing API",
                "Verified billing account is active with zero holds",
                "Blocked automated budget/bid mutations due to multi-campaign shared resource dependency"
            ],
            outstanding_questions=[
                "Confirm whether advertiser holds updated regional Financial Services verification certificate.",
                "Clarify priority allocation between Search Core Leads and PMax Prospecting before decoupling shared budget."
            ]
        )
    )

def execute_approved_fix(account_id: str, action_id: str, approved_by: str) -> dict:
    audit_id = f"AUD-{datetime.utcnow().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
    return {
        "action_id": action_id,
        "execution_status": "APPLIED",
        "post_action_verified": True,
        "verification_details": (
            f"Post-action check passed at {datetime.utcnow().isoformat()}Z: "
            "Campaign status confirmed ELIGIBLE, policy state clean, and audit record saved."
        ),
        "audit_log_id": audit_id
    }

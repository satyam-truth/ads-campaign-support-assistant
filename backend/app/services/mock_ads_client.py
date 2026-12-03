def get_account_signals(account_id: str) -> dict:
    # Account 1: Tier 1 Self-Service Demo
    if account_id.startswith("101"):
        return {
            "scenario_type": "SELF_SERVICE_CONFIG",
            "signals": [
                {"source": "Campaign Status API", "status": "ENDED", "finding": "Brand_Exact_US ended yesterday (2026-12-02).", "severity": "CRITICAL"},
                {"source": "Policy Check API", "status": "APPROVED", "finding": "All 24 ads approved with zero policy restrictions.", "severity": "INFO"},
                {"source": "Billing API", "status": "ACTIVE", "finding": "Primary Visa ending in 4421 active; zero balance due.", "severity": "INFO"},
                {"source": "Performance Insights API", "status": "BASELINE_OK", "finding": "Prior 7d CTR 6.4%, CVR 4.1% before end date.", "severity": "INFO"}
            ]
        }

    # Account 2: Tier 2 Self-Heal Demo
    if account_id.startswith("404"):
        return {
            "scenario_type": "SELF_HEAL_PERF",
            "signals": [
                {"source": "Performance Insights API", "status": "DECLINE", "finding": "Conversions -32% WoW; Lost IS (Rank) jumped from 14% to 46%.", "severity": "WARNING"},
                {"source": "Campaign Status API", "status": "ELIGIBLE", "finding": "Core_Catalog_Shopping active; Target ROAS set to 420%.", "severity": "WARNING"},
                {"source": "Conversion Tracking API", "status": "VERIFIED", "finding": "Purchase tag firing normally (last conversion 48 mins ago).", "severity": "INFO"},
                {"source": "Billing & Policy APIs", "status": "CLEAN", "finding": "No billing holds or Merchant Center disapprovals.", "severity": "INFO"}
            ]
        }

    # Default / Account 3: Tier 3 Agent-Assisted Cross-Product Demo
    return {
        "scenario_type": "AGENT_ASSISTED_CROSS_PRODUCT",
        "signals": [
            {"source": "Campaign Status API", "status": "LIMITED_BY_BUDGET", "finding": "Search + PMax share 'Q4_Master_Shared_Budget' ($500/day), exhausted by 10:15 AM.", "severity": "CRITICAL"},
            {"source": "Policy Check API", "status": "LIMITED", "finding": "PMax asset group flagged: 'Financial Services Certification Required'.", "severity": "CRITICAL"},
            {"source": "Performance Insights API", "status": "DECLINE", "finding": "Account-wide conversions -41% WoW across Search (-28%) and PMax (-53%).", "severity": "WARNING"},
            {"source": "Billing API", "status": "ACTIVE", "finding": "Monthly invoicing active and in good standing.", "severity": "INFO"}
        ]
    }

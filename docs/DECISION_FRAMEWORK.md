# One-Page Decision Framework: Tiered Campaign-Support Assistant

## End-to-End Orchestration Flow

```
[1. ISSUE INTAKE]
   │  User reports symptom (e.g., "Campaigns stopped serving / conversions dropped") + Account ID
   ▼
[2. UNIFIED SIGNAL COLLECTION] (Parallel Read-Only API Calls)
   ├── Campaign Status & Config API (Paused, Learning, Bid Strategy, Shared Budgets)
   ├── Policy Check API (Disapprovals, Limited Eligibility, Restricted Verticals)
   ├── Reporting & Performance Insights API (7d vs. prior 7d CTR, CVR, CPA, Impression Share)
   └── Billing API (Account Hold, Payment Declined, Credit Limit)
   ▼
[3. ROOT-CAUSE DIAGNOSIS & CONFIDENCE SCORING]
   ├── Correlate signals across products (Search, PMax, Shopping, Display)
   ├── Map shared dependencies (Shared Budgets, Portfolio Bidding, Conversion Actions)
   └── Output plain-language explanation + Evidence Table + Confidence Level (High/Med/Low)
   ▼
[4. RISK & BLAST-RADIUS ASSESSMENT]
   ├── Check Permissions & Policy Constraints (Never bypass policy or billing enforcement)
   ├── Evaluate Blast Radius (Single campaign vs. Shared resource / Cross-product impact)
   └── Assign Support Tier:
         │
         ├──► TIER 1: SELF SERVICE (Low Risk, Single-Entity, Explicit User Click)
         │      • Examples: Unpause accidentally paused campaign, fix broken final URL, renew expired end-date.
         │      • Action: Present 1-click fix button -> User approves -> Execute -> Verify.
         │
         ├──► TIER 2: SELF HEAL (Guarded Optimization, Predefined Safe Bounds, Audit Logged)
         │      • Examples: Adjust budget cap (+10-15% within limit), relax overly restrictive Target CPA.
         │      • Action: Show hypothesis + risk guardrails -> User approves -> Apply -> Run Post-Action Check.
         │
         └──► TIER 3: AGENT ASSISTED (High Risk, Policy Appeal, Billing Hold, or Multi-Campaign Blast Radius)
                • Examples: Cross-product PMax/Search cannibalization, Restricted Policy flag, Shared Budget deadlock.
                • Action: Freeze automated edits -> Generate Structured Specialist Handoff Packet.
   ▼
[5. POST-ACTION VALIDATION & AUDIT TRAIL]
   └── Re-query Status/Reporting APIs. Never mark "Resolved" until post-action check confirms state change.
```

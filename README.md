# Tiered Google Ads Campaign-Support Assistant

An AI-assisted troubleshooting, optimization, and safe remediation prototype for multi-product Google Ads campaigns (Search, Performance Max, Shopping, Display, Video).

## Architecture & Tiers
1. **SELF SERVICE (One Click):** Health checks, policy inspection, basic config fixes with user confirmation.
2. **SELF HEAL (Automated Resolution):** Guarded, low-risk optimizations with explicit approval, audit logging, and mandatory post-action validation.
3. **AGENT ASSISTED (Human-in-the-Loop):** Cross-campaign / cross-product blast-radius detection and structured specialist escalation packets.

## Quick Start
### 1. Backend (FastAPI + Python)
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate | macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2. Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173` in your browser.

## Hackathon Deliverables Included
- `backend/` & `frontend/`: Ready-to-run interactive prototype
- `docs/DECISION_FRAMEWORK.md`: One-page intake-to-resolution/escalation decision flow
- `docs/SCENARIO_COVERAGE_MATRIX.md`: Complete matrix of signals, logic, guardrails, and outputs
- `pitch/DEMO_SCRIPT_AND_PITCH.md`: Demo walkthrough covering the 3 minimum acceptance scenarios

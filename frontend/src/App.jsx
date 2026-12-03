import React, { useState } from 'react';

const PRESET_ACCOUNTS = [
  { id: '101-202-3030', label: '101-202-3030 (Tier 1: Self Service - Campaign Stopped)' },
  { id: '404-505-6060', label: '404-505-6060 (Tier 2: Self Heal - Conversions Dropped)' },
  { id: '707-808-9090', label: '707-808-9090 (Tier 3: Agent Assisted - Cross-Product Issue)' }
];

export default function App() {
  const [accountId, setAccountId] = useState(PRESET_ACCOUNTS[2].id);
  const [issue, setIssue] = useState('My campaigns are not delivering as expected and conversions dropped.');
  const [result, setResult] = useState(null);
  const [verification, setVerification] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleDiagnose = async (e) => {
    e.preventDefault();
    setLoading(true);
    setVerification(null);
    try {
      const res = await fetch('http://localhost:8000/api/v1/diagnose', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ account_id: accountId, reported_issue: issue })
      });
      const data = await res.json();
      setResult(data);
    } catch (err) {
      alert('Ensure FastAPI backend is running on http://localhost:8000');
    }
    setLoading(false);
  };

  const handleApproveFix = async () => {
    if (!result?.proposed_action) return;
    const res = await fetch('http://localhost:8000/api/v1/execute-fix', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        account_id: result.account_id,
        action_id: result.proposed_action.action_id,
        approved_by: 'demo_advertiser'
      })
    });
    const data = await res.json();
    setVerification(data);
  };

  return (
    <div style={{ fontFamily: 'system-ui, sans-serif', maxWidth: 920, margin: '2rem auto', padding: '0 1rem' }}>
      <h1>Tiered Google Ads Campaign-Support Assistant</h1>
      <p>Unified diagnostics across Campaign Status, Policy, Performance Insights, and Billing.</p>

      <form onSubmit={handleDiagnose} style={{ display: 'grid', gap: '1rem', background: '#f8fafc', padding: '1.5rem', borderRadius: 8 }}>
        <label>
          <strong>Select Demo Advertiser Account:</strong>
          <select value={accountId} onChange={(e) => setAccountId(e.target.value)} style={{ display: 'block', width: '100%', padding: 8, marginTop: 4 }}>
            {PRESET_ACCOUNTS.map((acc) => (
              <option key={acc.id} value={acc.id}>{acc.label}</option>
            ))}
          </select>
        </label>

        <label>
          <strong>Reported Issue:</strong>
          <textarea rows={2} value={issue} onChange={(e) => setIssue(e.target.value)} style={{ display: 'block', width: '100%', padding: 8, marginTop: 4 }} />
        </label>

        <button type="submit" disabled={loading} style={{ padding: '10px 16px', background: '#1a73e8', color: '#fff', border: 'none', borderRadius: 6, cursor: 'pointer', fontWeight: 'bold' }}>
          {loading ? 'Gathering Cross-Product Signals...' : 'Run Unified Diagnosis'}
        </button>
      </form>

      {result && (
        <div style={{ marginTop: '2rem', border: '1px solid #cbd5e1', borderRadius: 8, padding: '1.5rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ padding: '4px 10px', borderRadius: 4, background: '#e0f2fe', color: '#0369a1', fontWeight: 'bold' }}>
              TIER: {result.tier}
            </span>
            <span>Confidence: <strong>{result.confidence}</strong></span>
          </div>

          <h2 style={{ marginTop: '1rem' }}>Plain-Language Diagnosis</h2>
          <p>{result.root_cause_explanation}</p>

          <h3>Consolidated Signal Evidence</h3>
          <ul>
            {result.signals.map((sig, i) => (
              <li key={i} style={{ marginBottom: 6 }}>
                <strong>[{sig.severity}] {sig.source} ({sig.status}):</strong> {sig.finding}
              </li>
            ))}
          </ul>

          {result.proposed_action && (
            <div style={{ background: '#f0fdf4', border: '1px solid #86efac', padding: '1rem', borderRadius: 6, marginTop: '1rem' }}>
              <h3>Recommended Safe Action: {result.proposed_action.title}</h3>
              <p>{result.proposed_action.description}</p>
              <p><strong>Expected Impact:</strong> {result.proposed_action.expected_impact}</p>
              <p><strong>Guardrails:</strong> {result.proposed_action.guardrails.join(' • ')}</p>
              <button onClick={handleApproveFix} style={{ padding: '8px 14px', background: '#16a34a', color: '#fff', border: 'none', borderRadius: 6, cursor: 'pointer', fontWeight: 'bold' }}>
                Approve & Execute with Post-Action Check
              </button>
            </div>
          )}

          {verification && (
            <div style={{ background: '#ecfdf5', border: '2px solid #059669', padding: '1rem', borderRadius: 6, marginTop: '1rem' }}>
              <strong>Post-Action Validation Confirmed</strong> (Audit ID: {verification.audit_log_id})
              <p>{verification.verification_details}</p>
            </div>
          )}

          {result.escalation_packet && (
            <div style={{ background: '#fef2f2', border: '1px solid #fca5a5', padding: '1rem', borderRadius: 6, marginTop: '1rem' }}>
              <h3>Human Specialist Escalation Packet ({result.escalation_packet.case_id})</h3>
              <p><strong>Summary:</strong> {result.escalation_packet.summary}</p>
              <p><strong>Cross-Product Blast Radius:</strong></p>
              <ul>
                {result.escalation_packet.cross_product_impact.map((item, idx) => <li key={idx}>{item}</li>)}
              </ul>
              <p><strong>Outstanding Questions for Specialist:</strong></p>
              <ul>
                {result.escalation_packet.outstanding_questions.map((q, idx) => <li key={idx}>{q}</li>)}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

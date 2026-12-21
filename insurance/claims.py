"""Claim flow: damage reported, verified against ledger, paid or denied."""
def evaluate_claim(agent_score, verified_tasks, damage, coverage, revoked=False):
    if revoked: return {"decision": "denied", "reason": "passport_revoked", "payout": 0}
    if verified_tasks < 3: return {"decision": "denied", "reason": "uninsurable_unproven", "payout": 0}
    payout = min(damage, coverage)
    return {"decision": "approved", "reason": "within_coverage", "payout": payout}

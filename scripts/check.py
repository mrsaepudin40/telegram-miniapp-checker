#!/usr/bin/env python3
"""Score a Telegram mini-app / bot before working it daily. Stdlib only, no network."""
import json, math, sys

def clamp(x, lo=0, hi=100):
    return max(lo, min(hi, x))

def check(s):
    blockers, notes = [], []
    daily = float(s.get("daily_earn_usd", 0) or 0)
    minutes = float(s.get("minutes_per_day", 0) or 0)
    withdraw_min = float(s.get("withdraw_min_usd", 0) or 0)
    balance = float(s.get("current_balance_usd", 0) or 0)
    fee_pct = float(s.get("withdraw_fee_percent", 0) or 0)
    ads = float(s.get("ads_required_per_day", 0) or 0)
    ref_req = int(s.get("referral_required_count", 0) or 0)
    ref_have = int(s.get("referrals_have", 0) or 0)
    deadline = s.get("days_until_deadline")

    usd_per_hour = daily / (minutes / 60) if minutes > 0 else 0.0
    remaining = max(0.0, withdraw_min - balance)
    days_to_withdraw = 0 if remaining == 0 else (math.ceil(remaining / daily) if daily > 0 else None)
    net_at_min = withdraw_min * (1 - fee_pct / 100)

    if s.get("requires_deposit"):
        blockers.append("requires a deposit / paid upgrade to earn or withdraw")
    if s.get("requires_kyc") and not s.get("kyc_acceptable", False):
        blockers.append("requires KYC that is not acceptable")
    if ref_req > ref_have:
        blockers.append(f"withdraw gated by {ref_req} referrals, only {ref_have} in hand")
    if daily <= 0:
        blockers.append("no measurable daily earning rate")
    if deadline is not None and days_to_withdraw is not None and days_to_withdraw > float(deadline):
        blockers.append(f"cannot reach withdraw minimum before deadline ({days_to_withdraw}d needed, {deadline}d left)")

    # Score: value/hour 30, days-to-withdraw 25, payout proof 15, official link 10, fee 10, ad burden 10
    score = 0.0
    score += 30 * clamp(usd_per_hour / 1.0, 0, 1)          # $1/hour = full marks
    if days_to_withdraw is not None:
        score += 25 * clamp(1 - days_to_withdraw / 90, 0, 1)  # 90+ days = 0
    if s.get("payout_proof"):
        score += 15
    else:
        notes.append("no verified payout proof — internal balance is not money yet")
    if s.get("official_link_verified"):
        score += 10
    else:
        notes.append("official link not verified — impersonator bots are common")
    score += 10 * clamp(1 - fee_pct / 25, 0, 1)            # 25% fee = 0
    score += 10 * clamp(1 - ads / 20, 0, 1)                # 20 ads/day = 0
    if s.get("requires_wallet_connect"):
        notes.append("wallet connect requested — use a fresh/burner wallet, never a main wallet")
        score -= 5
    score = round(clamp(score))

    if blockers:
        verdict = "SKIP"
        score = min(score, 20)
    elif score >= 75:
        verdict = "WORK"
    elif score >= 45:
        verdict = "WORK LIGHT"
    else:
        verdict = "SKIP"

    return {
        "app_name": s.get("app_name", "unknown"),
        "verdict": verdict,
        "score": score,
        "usd_per_hour": round(usd_per_hour, 2),
        "days_to_withdraw": days_to_withdraw,
        "net_at_withdraw_min_usd": round(net_at_min, 2),
        "hard_blockers": blockers,
        "notes": notes,
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: check.py <snapshot.json>", file=sys.stderr); sys.exit(2)
    with open(sys.argv[1]) as f:
        print(json.dumps(check(json.load(f)), indent=2))

# Telegram Mini-App Rules

Build one JSON snapshot per app from its official bot/app page and,
where possible, a real withdraw screen — never from a channel post's
promised rate alone. Internal points are worth only what a verified
payout proves; until then value them at your own conservative rate.

## Fields
- `app_name` — bot/app name as shown in Telegram.
- `daily_earn_usd` — realistic free daily earning, converted to USD at a
  conservative rate (0 if the token has no market / no payout proof and
  you refuse to guess — that is a hard blocker, on purpose).
- `minutes_per_day` — honest daily time including ads and check-ins.
- `withdraw_min_usd`, `current_balance_usd` — minimum and current balance, USD.
- `payout_proof` — true only if a real payout to a wallet/exchange is verified.
- `official_link_verified` — link traced to the project's official channel/site.
- `requires_deposit`, `requires_kyc`, `kyc_acceptable`,
  `requires_wallet_connect` — gates found in the app itself.
- `referral_required_count`, `referrals_have` — referral gate on withdraw.
- `withdraw_fee_percent`, `ads_required_per_day`.
- `days_until_deadline` — optional; season/airdrop end if announced.

## Scoring (0-100)
Value per hour 30 ($1/h = full), days to withdraw 25 (90+ days = 0),
payout proof 15, official link 10, withdraw fee 10 (25% = 0),
ad burden 10 (20/day = 0), wallet connect -5.

## Hard blockers (verdict SKIP, score capped at 20)
Deposit required; KYC required and not acceptable; withdraw gated by
referrals you do not have; no measurable daily earning; withdraw
minimum unreachable before the deadline.

## Verdicts
- **WORK** (>=75): add to the daily routine.
- **WORK LIGHT** (>=45): free tasks only, revisit after payout proof.
- **SKIP** (<45 or any blocker): do not spend daily time on it.

## Safety
Never deposit, buy an upgrade, submit KYC, or connect a main wallet to
unlock a withdraw. A balance that cannot be withdrawn is not income.

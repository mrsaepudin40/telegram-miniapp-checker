# Telegram Mini-App Checker

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![Python 3](https://img.shields.io/badge/python-3-blue)](scripts/check.py) [![API key: not required](https://img.shields.io/badge/API%20key-not%20required-brightgreen)](reference/miniapp-rules.md)

Score a Telegram mini-app or bot **before** working it daily — realistic
dollars per hour, days to reach the withdraw minimum at the free rate,
payout proof, official-link verification, deposit/KYC/referral gates,
withdraw fee, and ad burden — with a **WORK / WORK LIGHT / SKIP** verdict.

A balance that cannot be withdrawn is not income. This checker catches
the referral-gated, deposit-gated, and deadline-impossible apps before
weeks of daily taps are spent on them.

## Quick start

```bash
python3 scripts/check.py examples/sample-work.json
python3 scripts/check.py examples/sample-light.json
python3 scripts/check.py examples/sample-skip.json
```

Python 3 standard library only. No network, no API key, nothing to install.

## How it scores (0-100)

| Component | Points |
|---|---|
| Value per hour ($1/h = full) | 30 |
| Days to withdraw (90+ days = 0) | 25 |
| Verified payout proof | 15 |
| Official link verified | 10 |
| Withdraw fee (25% = 0) | 10 |
| Ad burden (20/day = 0) | 10 |
| Wallet connect requested | -5 |

**Hard blockers** force SKIP (score capped at 20): deposit required,
KYC required and not acceptable, withdraw gated by referrals you do not
have, no measurable daily earning, or a withdraw minimum unreachable
before the deadline.

Verdicts: **WORK** >= 75, **WORK LIGHT** >= 45, otherwise **SKIP**.

See `reference/miniapp-rules.md` for the snapshot format and
`SKILL.md` for the agent workflow. Example snapshots and their verified
outputs live in `examples/`.

## License

MIT — see [LICENSE](LICENSE).

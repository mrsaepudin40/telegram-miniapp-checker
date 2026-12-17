---
name: telegram-miniapp-checker
description: Score a Telegram mini-app or bot before working it daily — realistic dollars per hour, days to reach the withdraw minimum, payout proof, official-link verification, deposit/KYC/referral gates, withdraw fee and ad burden — with a WORK, WORK LIGHT, or SKIP verdict. No network, no API key.
summary: Check the mini-app before the daily routine, so weeks of taps are never spent on a balance that cannot be withdrawn.
version: 1.0.0
tags: [telegram, mini-app, bot, airdrop, free-tasks, withdraw, crypto]
keywords: [telegram mini app worth it, bot withdraw minimum, referral gate, payout proof, dollars per hour]
use_cases:
  - Decide which of several new Telegram bots deserve a daily routine slot
  - Catch a referral-gated withdraw before weeks of farming
  - Reject a deposit/KYC-gated app dressed up as free
  - Compare two mini-apps on dollars per hour and days to withdraw
docs_url: https://github.com/mrsaepudin40/telegram-miniapp-checker
---

# Telegram Mini-App Checker

Score a Telegram mini-app or bot before working it daily:
realistic dollars per hour, days to reach the withdraw
minimum at the free earning rate, payout proof, official-link
verification, deposit/KYC/referral gates, withdraw fee, and
ad burden — scored 0 to 100, verdict **WORK**, **WORK LIGHT**,
or **SKIP**.

Use when a new bot/mini-app appears and you must decide
whether it earns a daily routine slot. Do NOT use it to
automate taps, bypass ads, or fake referrals — it only scores
a snapshot you supply.

## What this skill does NOT do

It never opens Telegram, starts a bot, connects a wallet,
deposits, or submits KYC. The agent reads the app's own
screens (especially the withdraw screen); the checker only
scores the snapshot. A channel post promising a rate is not
proof — verify gates in the app itself, and treat an
unwithdrawable internal balance as worth zero until a real
payout is proven.

## Requirements

Python 3, terminal, read/write access. No network, no API
key, nothing to install. `scripts/check.py` is standard
library only.

## Workflow

### 1. Inspect the app and build the snapshot
From the official bot/app (verify the link against the
project's official channel/site first), build one JSON object
per `reference/miniapp-rules.md`: `app_name`,
`daily_earn_usd` (conservative), `minutes_per_day`,
`withdraw_min_usd`, `current_balance_usd`, `payout_proof`,
`official_link_verified`, `requires_deposit`, `requires_kyc`,
`requires_wallet_connect`, `referral_required_count`,
`referrals_have`, `withdraw_fee_percent`,
`ads_required_per_day`, and optionally `kyc_acceptable`,
`days_until_deadline`.

### 2. Run the checker
`python3 scripts/check.py examples/sample-work.json`

### 3. Act on the verdict
WORK: add to the daily routine. WORK LIGHT: free tasks only,
revisit after payout proof. SKIP: do not spend daily time;
any hard blocker (deposit, unacceptable KYC, unmet referral
gate, unreachable minimum) means SKIP regardless of score.

## Examples
`examples/sample-work.json`, `sample-light.json`, and
`sample-skip.json`, each with its verified
`sample-report-*.json` output.

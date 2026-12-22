#!/usr/bin/env python3
"""Transaction anomaly detector demo (synthetic data only).

Scores bank transactions for account-takeover patterns: new device,
new payee, unusual hour, amount spike vs account history, velocity
bursts, and impossible travel. Pure stdlib; no real customer data.
"""
import argparse, csv, json, math, statistics, sys
from collections import defaultdict
from datetime import datetime

WEIGHTS = {"new_device": 25, "new_payee": 20, "odd_hour": 10,
           "amount_spike": 25, "velocity": 20, "impossible_travel": 30}

def parse(ts):
    return datetime.fromisoformat(ts)

def score_transactions(txns):
    """txns: list of dicts. Returns list with score, level, reasons."""
    history = defaultdict(list)
    seen_devices, seen_payees, last_loc = defaultdict(set), defaultdict(set), {}
    out = []
    for t in sorted(txns, key=lambda x: x["timestamp"]):
        acct, reasons, score = t["account"], [], 0
        amt, when = float(t["amount"]), parse(t["timestamp"])
        if history[acct]:
            if t["device"] not in seen_devices[acct]:
                score += WEIGHTS["new_device"]; reasons.append("new device")
            if t["payee"] not in seen_payees[acct]:
                score += WEIGHTS["new_payee"]; reasons.append("new payee")
            amounts = [h[1] for h in history[acct]]
            med = statistics.median(amounts)
            if med > 0 and amt > max(5 * med, med + 50000):
                score += WEIGHTS["amount_spike"]; reasons.append(f"amount {amt:,.0f} vs median {med:,.0f}")
            recent = [h for h in history[acct] if (when - h[0]).total_seconds() < 3600]
            if len(recent) >= 3:
                score += WEIGHTS["velocity"]; reasons.append(f"{len(recent)+1} txns in 1h")
            prev = last_loc.get(acct)
            if prev and prev[1] != t.get("city"):
                hours = max((when - prev[0]).total_seconds() / 3600, 0.01)
                if hours < 2:
                    score += WEIGHTS["impossible_travel"]
                    reasons.append(f"city change {prev[1]}->{t.get('city')} in {hours:.1f}h")
        if when.hour < 5:
            score += WEIGHTS["odd_hour"]; reasons.append(f"odd hour {when.hour}:00")
        level = "HIGH" if score >= 60 else "MEDIUM" if score >= 35 else "LOW"
        out.append({**t, "score": score, "level": level, "reasons": reasons})
        history[acct].append((when, amt))
        seen_devices[acct].add(t["device"]); seen_payees[acct].add(t["payee"])
        last_loc[acct] = (when, t.get("city"))
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv_file", help="CSV: timestamp,account,amount,device,payee,city")
    ap.add_argument("--min-score", type=int, default=35)
    a = ap.parse_args()
    with open(a.csv_file, newline="") as f:
        txns = list(csv.DictReader(f))
    flagged = [t for t in score_transactions(txns) if t["score"] >= a.min_score]
    for t in flagged:
        print(f"[{t['level']} {t['score']}] {t['timestamp']} {t['account']} "
              f"BDT {float(t['amount']):,.0f} -> {t['payee']}: {'; '.join(t['reasons'])}")
    print(f"\n{len(flagged)}/{len(txns)} transactions flagged (score >= {a.min_score})")
    return 0

if __name__ == "__main__":
    sys.exit(main())

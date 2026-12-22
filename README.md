# Bangladesh Bank Attack Response — White-Hat Playbook

A permission-first incident response playbook for bank account attacks in
Bangladesh (credential theft, OTP fraud, account takeover, mule transfers),
plus a working transaction anomaly detector demo.

> **White-hat rule:** never test or access a bank system without written
> permission. Everything here is defensive: detection, containment,
> reporting, and customer protection.

## The playbook

### 0. Permission and scope first
- Written authorization from the bank's CISO / head of IT security before
  any testing, log access, or customer-data handling.
- Agree scope, data-handling rules, and a single point of contact.

### 1. Collect indicators of compromise (IOCs)
- Affected accounts, timestamps, IPs, device fingerprints, payee/mule
  accounts, phone numbers used for OTP/social engineering.
- Preserve evidence: hash log exports, record chain of custody.
- Use [`templates/ioc-checklist.md`](templates/ioc-checklist.md).

### 2. Contain
- Revoke compromised credentials, kill active sessions/tokens, force
  password + PIN reset, rebind MFA to verified devices.
- Freeze or hold suspicious outbound transfers; flag mule payees.
- Block attacker IPs / device fingerprints at WAF and API gateway.

### 3. Detect the pattern
- Transaction anomaly rules: new device + new payee, amount spike vs
  account median, velocity bursts, odd hours, impossible travel.
- Hold-and-callback for high-risk transfers (new payee above threshold).
- Demo detector in this repo: [`anomaly_detector.py`](anomaly_detector.py).

### 4. Forensics
- Core banking, internet/mobile banking API, and OTP gateway logs.
- Timeline reconstruction: first login anomaly → OTP events → transfers.
- Check for insider access, vendor/remote-access abuse, malware C2.

### 5. Report and share
- Report to **Bangladesh Bank** (payment systems / ICT security) and,
  where fraud is confirmed, to law enforcement (CID / Cyber Police Centre).
- Share anonymized IOCs with peer banks so mule networks get blocked
  everywhere, not just at one bank.

### 6. Customer awareness
- Never share OTP/PIN — bank staff will never ask.
- Verify callers: hang up, call the number on the card.
- Enable transaction alerts; report unknown debits immediately.
- Template: [`templates/customer-awareness.md`](templates/customer-awareness.md).

## Anomaly detector demo

Synthetic data only — no real customer data.

```bash
python3 anomaly_detector.py examples/synthetic_transactions.csv
python3 -m unittest test_anomaly_detector -v
```

Output flags the 3 AM account-takeover burst (new device, new payees,
amount spike, velocity, impossible travel) as HIGH risk.

## Templates
- [`templates/ioc-checklist.md`](templates/ioc-checklist.md) — IOC collection
- [`templates/incident-report.md`](templates/incident-report.md) — incident report
- [`templates/customer-awareness.md`](templates/customer-awareness.md) — customer notice (EN/BN)

## Author
Mehedi Hasan — Network & Cybersecurity Professional, Dhaka.
[LinkedIn](https://www.linkedin.com/in/mehediofficials) ·
[Infrizo IT Solutions](https://infrizo.com)

MIT License.

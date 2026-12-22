# IOC Collection Checklist

Incident ID: ______  Bank: ______  Analyst: ______  Date (Asia/Dhaka): ______

## Accounts
- [ ] Affected account numbers (masked in reports)
- [ ] First anomalous login time / channel (app, web, USSD, agent)
- [ ] Credential reset / MFA rebind timestamps

## Network & device
- [ ] Source IPs + ASN / VPN or proxy indicators
- [ ] Device fingerprints, user agents, app versions
- [ ] SIM change / phone number used for OTP

## Money movement
- [ ] Payee / mule account numbers and receiving banks
- [ ] Amounts, timestamps, transaction references
- [ ] Cash-out points (ATM, agent, mobile financial service)

## Social engineering
- [ ] Caller numbers, scripts used, fake pages/apps (URLs, APK hashes)
- [ ] SMS / message screenshots preserved with hashes

## Evidence handling
- [ ] Log exports hashed (SHA-256) and stored read-only
- [ ] Chain of custody recorded
- [ ] Bangladesh Bank / law-enforcement report reference

# SOC Interview Q&A (Original, Practical)

Short answers I’d give in interviews (Blue Team / SOC).

## 1. What do you do when you get a SIEM alert?
I validate the alert first: source, severity, timestamp, affected asset/user. Then I check context and corroborating logs (EDR, auth, DNS, firewall). If evidence shows malicious activity, I contain and escalate with a clear timeline.

## 2. False positive vs true positive?
A false positive is an alert that fired but activity is benign/wrongly detected. A true positive is confirmed malicious or risky activity. I document why — that helps tuning.

## 3. What logs do you check for suspicious login?
Auth logs (success/fail), source IP/geo, device, MFA events, password reset events, mailbox rules, and endpoint activity after login.

## 4. What is alert triage?
Quick decision-making: is this real, what’s the impact, what’s the scope, and what action is needed now.

## 5. How do you handle phishing?
Verify headers/sender, analyze URL/hash safely, check who else received it, confirm clicks/credential use, block/purge/reset as needed, and record IOCs.

## 6. What makes a good incident note?
Clear timeline (UTC), affected assets, evidence, actions taken, impact, and next steps. No assumptions.

## 7. Splunk/QRadar/Sentinel in one line?
They collect and correlate logs so we can detect, investigate, and respond faster. Tool differs, investigation logic stays the same.

## 8. What is threat hunting?
Proactive search for suspicious behavior that didn’t trigger a clean alert, using hypotheses and log evidence.

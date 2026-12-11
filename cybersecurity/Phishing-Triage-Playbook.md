# Phishing Triage Playbook (Original)

When a user reports a suspicious email, speed matters — but so does evidence.

## 1. Capture the basics
- Reported by (user), time reported
- Subject, sender display name, sender address
- Recipient(s), mailbox, message ID
- Was link clicked? Attachment opened? Credentials entered?

## 2. Header & sender checks
- Check SPF/DKIM/DMARC results (pass/fail/softfail)
- Look at Reply-To vs From (common trick)
- Check sending domain age/lookalike (rn vs m, extra letters)
- Trace received path if needed

## 3. URL / attachment analysis
- Do NOT click directly on user endpoint.
- Copy URL, defang it (`hxxp`, `[.]`)
- Check reputation in sandbox/intel (VirusTotal, URLscan, etc.)
- For attachments: hash it (SHA256), check reputation, detonate in sandbox if policy allows

## 4. Scope the impact
- Who else received the same sender/subject/hash/URL?
- Any outbound connection to the URL/domain?
- Any login after click? New MFA prompt? Mailbox forwarding rule?

## 5. Contain
- Block sender/domain/URL/hash where appropriate.
- Purge emails from mailboxes (if admin process exists).
- Reset creds / revoke sessions if credentials entered.
- Isolate endpoint if malware executed.

## 6. Classify
- Phishing / spearphish / spam / marketing / benign
- Credential harvest / malware delivery / BEC / scam

## 7. Close with notes
- IOCs (domains, IPs, hashes, sender)
- Affected users and actions taken
- Recommendation: user awareness, rule tuning, blocklist update

## My quick verdict rule
If there is **credential entry or malware execution**, treat as incident until proven otherwise.

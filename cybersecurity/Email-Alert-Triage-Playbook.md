# Email Alert Triage Playbook (Original)

Use this when a suspicious email is reported or an email-alert hits the queue.

## 1. Capture the basics
- Reporter/user, mailbox, reported time (UTC + local)
- Subject, sender display name, sender address, reply-to
- Message-ID, URLs, attachments, hashes (if any)
- User action: opened / clicked / replied / entered credentials / downloaded

## 2. Quick verdict checks
- **SPF/DKIM/DMARC:** pass/fail/alignment mismatch?
- **Lookalike domain?** (extra char, swapped letters, wrong TLD)
- **Urgency/lure:** payment, MFA reset, invoice, shared doc, HR/payroll
- **URL reputation:** sandbox/URL scan (defang before sharing: `hxxps://` / `[.]`)

## 3. Scope
- Search mailbox/logs for same sender/subject/URL/hash across users
- Who clicked? Who submitted credentials?
- Any follow-up sign-in, MFA fatigue, mailbox rule, forwarding rule?

## 4. Contain
- Block sender/domain/URL/hash (per process)
- Purge/quarantine emails
- Reset password + revoke sessions if creds exposed
- Isolate endpoint if attachment executed

## 5. Evidence to save
- Original headers, URL, hash, affected users, timeline, actions taken

## 6. Close
- True Positive / False Positive / Benign
- Add detection/tuning note (what would catch this earlier?)

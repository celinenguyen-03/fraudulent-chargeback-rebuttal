---
name: fraudulent-chargeback-rebuttal
description: Build the evidence package (rebuttal PDF plus shipping documentation PDF) for a "Fraudulent" / "Unauthorized" card chargeback, mainly on Shopify Payments, and tell the merchant where to upload each file. Use whenever a merchant mentions a fraud or unauthorized-transaction chargeback, "the cardholder didn't authorize this", or shares screenshots of such a dispute. Not for other dispute reasons.
---

# Fraudulent chargeback rebuttal

The question the reviewer decides is whether the real cardholder made this purchase. Every section should help answer it, using only what the evidence shows. One unsupported or contradicted statement can discredit the whole file.

Scope is the Fraudulent / Unauthorized reason. For any other reason, say this skill does not cover it.
Reply in the user's language. Write the documents in English unless asked otherwise.

## Workflow
1. Collect evidence using `references/evidence.md`. Ask for what is missing.
2. Read `references/structure.md` for section order and how to word each argument.
3. Ask for merchant settings you do not know: store name, support email, website, billing descriptor. Never reuse another store's.
4. Fill a case file shaped like `assets/case.example.json`, then run
   `python scripts/build_rebuttal.py case.json out/` (needs `python-docx`; LibreOffice makes PDF/A).
5. Render every page. Check each sentence against its screenshot, especially dates, amounts and address.
6. Deliver both PDFs with the upload steps in `references/upload.md`, the deadline, and any weak or unfavorable points.

## Evidence rules
- Do not claim OTP, 3-D Secure or an "additional security check" unless the gateway data or a log shows it. A dropdown option on the response page is not evidence.
- Read third-party documents (bank forms, carrier letters) in full. Report what they say on both sides; never quote only the favorable boxes, and never treat a blank box as a finding.
- A shipping label shows where the parcel was addressed, not that it arrived. A carrier letter that repeats last-mile data is not an independent source.
- "No reply" or "no prior contact" needs the mailbox (including Spam and Trash) and message log to have been checked.
- If two documents disagree (delivery date, protection status), state it accurately or ask.
- If the evidence shows the order was not the cardholder's, or nothing was delivered, say so and suggest accepting.

## Privacy
Case files and screenshots hold customer personal data. Keep them out of version control; examples use fictional data.

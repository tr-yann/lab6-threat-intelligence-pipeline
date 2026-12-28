# Threat Intelligence Briefing: Operation Silent Shadow

**Date:** 11 December 2026  
**Classification:** TLP:AMBER (limited disclosure within the authorised sharing community)  
**Prepared by:** Threat Intelligence Analyst

> **Training scenario:** This briefing is entirely fictional. The campaign name, attribution, narrative and indicators are synthetic. They are not verified threat intelligence and must not be used for blocking, hunting, external distribution or incident attribution.

## 1. Executive summary
This exercise models a spearphishing report affecting financial institutions in Europe. The fictional scenario uses an unverified claim of activity associated with APT29 to practise confidence assessment. No attribution is made. An indicator or infrastructure overlap alone is insufficient to identify an actor.

## 2. Synthetic indicators
The following values are reserved examples or non-operational placeholders:
- **Example IPv4 address:** `198.51.100.45` (TEST-NET-2 documentation range; not a live C2 indicator).
- **Example domain:** `secure-finance-portal.example` (reserved example namespace; not a live phishing domain).
- **Example SHA-256:** `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (hash of an empty file; not evidence of malware).

Do not submit these values to production blocklists or describe them as indicators collected from a real campaign.

## 3. Illustrative business impact
A comparable real campaign could create regulatory, reputational and operational consequences. Actual duties depend on the affected entity, processing, incident facts, legal scope and applicable reporting thresholds. GDPR and DORA fines are not automatic consequences of a phishing incident.

## 4. Exercise actions
- Validate any real indicator using authoritative sources and internal telemetry before containment.
- Preserve source, collection time, confidence, context, expiry and false-positive review.
- Do not block or force password resets solely because a user encountered an unverified domain. Confirm interaction, credential submission or compromise and follow the incident process.
- Review email authentication controls, including SPF, DKIM and DMARC, using a staged deployment plan.
- Record decisions and evidence as synthetic exercise outputs.

This briefing is an analyst-training artefact, not a live threat report.
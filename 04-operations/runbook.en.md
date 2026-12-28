[Lire en Français](runbook_fr.md) | English Version

# Operational Runbook: Threat Intelligence

## 1. Collection and triage
- Review approved OSINT sources, supplier advisories and ISAC notifications according to the intelligence requirements.
- Validate source reliability, date, handling restrictions, indicator type and context before ingestion.
- Run `python ioc_ingester.py` only with the approved input file and configured MISP instance. Review the proposed event and attributes before sharing.
- Treat MISP threat-level values as event-level assessments, not independently verified severity or attribution.

## 2. Internal and external sharing
- The repository does not implement a live MISP-to-Wazuh STIX/TAXII feed or automated firewall blocking. Export, transfer and SIEM ingestion require separately configured and tested integrations.
- Share indicators with internal teams only after analyst review, with source, confidence, expiry, false-positive considerations and handling markings.
- Share externally only under an approved information-sharing arrangement, applicable legal basis and TLP restrictions. Remove personal, sensitive or unverified data.

## 3. Tool maintenance and evidence
- Rotate API keys according to the organisation's secrets policy and immediately after suspected exposure; a fixed 90-day cycle is an internal choice, not a universal requirement.
- Back up MISP data according to business criticality, recovery objectives and approved retention requirements; test restoration.
- Retain source references, ingestion logs, MISP event IDs, review decisions and sharing records.
- Do not use synthetic briefing indicators as operational blocklists.
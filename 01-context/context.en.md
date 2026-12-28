[Lire en Français](context_fr.md) | English Version

# Context: Threat Intelligence Pipeline

## Business Problem
The Security Operations Center (SOC) receives alerts and blocks malicious infrastructure, but analysts need context to understand the activity, assess confidence and determine whether an indicator relates to a wider campaign. Management wants intelligence that supports prioritised defensive decisions rather than an unfiltered list of indicators.

## Regulatory and Compliance Context
- **NIST CSF 2.0:** ID.RA-01 supports identifying and recording vulnerabilities and threats; DE.AE-02 supports analysing potentially adverse events.
- **ISO/IEC 27001:2022 Annex A.5.7:** Threat intelligence should be collected and analysed.
- **NIS2 Article 21:** A structured threat-intelligence capability can support the organisation's risk analysis and information-system security policies where NIS2 applies. NIS2 does not prescribe MISP or require a standalone threat-intelligence platform.

## Success Criteria
1. **Platform:** A MISP instance runs locally for the lab.
2. **Automation:** A Python script ingests a JSON threat-data file, validates and normalises its contents, then formats supported records for MISP.
3. **Actionable Output:** An intelligence briefing explains the threat, its relevance to the organisation, confidence and limitations, and recommended defensive actions.


This is a training and portfolio exercise. The organisation, threat data and campaign references are illustrative; no live threat-intelligence assessment or operational deployment is claimed.

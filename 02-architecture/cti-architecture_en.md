[Lire en Français](cti-architecture_fr.md) | English Version

# Threat Intelligence Architecture

## 1. The Intelligence Cycle
Threat intelligence is a disciplined process, not simply a list of suspicious IP addresses. This architecture follows a practical intelligence cycle:
1. **Direction:** Define the organisation's intelligence requirements and priority threats (for example, ransomware activity affecting its sector).
2. **Collection:** Gather relevant data from OSINT, commercial feeds and information-sharing communities, subject to source terms and handling restrictions.
3. **Processing:** Validate, deduplicate and normalise raw data into structured formats such as STIX 2.1 or JSON.
4. **Analysis:** Assess context, source reliability, indicator confidence, relevance and alternative explanations. Avoid attributing activity to an actor based on an indicator alone.
5. **Dissemination:** Share appropriately sanitised intelligence with defensive teams and decision-makers, applying handling markings and need-to-know controls.

## 2. Component Design

### MISP (Platform)
- **Role:** An open-source platform for collecting, correlating, analysing and sharing threat information and indicators.
- **Why MISP?** It provides event management, taxonomies, galaxies, warning lists and sharing controls. The platform can support mappings such as MITRE ATT&CK where relevant; it does not make an indicator reliable or an attribution conclusive.

### Python (Ingester)
- **Role:** Controlled data ingestion. The script validates input, normalises supported indicators and connects to the MISP API to create an event and attach attributes such as IP addresses, domains or file hashes.
- **Safeguards:** Reject malformed input, preserve source references and timestamps, avoid duplicate records, and do not publish sensitive or unverified indicators without review.

### Intelligence Briefing
- **Role:** Translate technical observations into decisions. The briefing explains what is known, what remains uncertain, why the information matters and which proportionate defensive actions are recommended.

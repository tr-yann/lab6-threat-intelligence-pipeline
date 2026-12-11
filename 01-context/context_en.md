[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Threat Intelligence Pipeline

## Business Problem
The company's Security Operations Center (SOC) is reactive. They see a firewall block an IP, but they don't know who is behind it, what malware they use, or if the attack is part of a larger campaign. Management wants proactive defense. 

## Regulatory and Compliance Constraints
- **NIST CSF 2.0**: ID.RA-01 (Vulnerabilities and threats are identified) and DE.AE-02 (Potentially adverse events are analyzed to understand attack targets).
- **ISO 27001:2022 A.5.7**: Threat intelligence (Information relating to information security threats shall be collected and analyzed).
- **NIS2**: Requires an understanding of the threat environment for critical entities.

## Success Criteria
1. **Platform:** A working MISP instance running locally.
2. **Automation:** A Python script that ingests a JSON file of threat data and formats it for MISP.
3. **Actionable Output:** A markdown intelligence briefing that answers three questions: What is the threat? Why does it matter to us? What should we do about it?


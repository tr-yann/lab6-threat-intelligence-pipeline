[🇫🇷 Lire en Français](retrospective_fr.md) | 🇬🇧 English Version

# Retrospective: Lab 6

## What Worked Well
- **Intelligence Cycle:** Structuring the lab around the intelligence cycle (Direction, Collection, Processing, Analysis, Dissemination) proved that CTI is a process, not just a tool.
- **API Automation:** Writing the Python script to interact with the MISP API showed how to eliminate manual data entry, which is a major bottleneck in SOC operations.

## What I Would Do Differently
- **STIX/TAXII Integration:** For a production environment, I would use the `taxii2-client` Python library to pull feeds directly from STIX/TAXII servers instead of relying on local JSON files.
- **SIEM Integration:** I would add a script that pulls the ingested IOCs from MISP and automatically generates Wazuh rules (like the ones in Lab 3) to block the traffic.

## Residual Risks
- The MISP API key is hardcoded in the Python script for lab purposes. In production, it must be stored in environment variables or a secrets manager.
- The intelligence briefing is based on a mock scenario. Real CTI requires human analysts to verify sources and context.


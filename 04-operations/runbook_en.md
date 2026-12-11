[🇫🇷 Lire en Français](runbook_fr.md) | 🇬🇧 English Version

# Operational Runbook: Threat Intelligence

## 1. Daily Operations
- Monitor OSINT feeds and ISAC notifications for new campaigns.
- Run `python ioc_ingester.py` to push new IOCs into MISP.
- Review the MISP dashboard for high-severity events (Threat Level 1 or 2).

## 2. Intelligence Sharing
- **Internal:** Export MISP events as STIX 2.1 format and send them to the SIEM (Wazuh) for automated blocking.
- **External:** Share sanitized IOCs with sector peers via the local ISAC, adhering to TLP (Traffic Light Protocol) markings.

## 3. Tool Maintenance
- MISP API keys must be rotated every 90 days.
- The MISP database must be backed up weekly.


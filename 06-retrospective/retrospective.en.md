[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 6

## What Worked Well
- **Intelligence cycle:** Structuring the lab around direction, collection, processing, analysis and dissemination illustrates a process-oriented CTI approach. The exercise does not establish operational intelligence capability or validate the fictional indicators.
- **API Automation:** Writing the Python script to interact with the MISP API showed how to eliminate manual data entry, which is a major bottleneck in SOC operations.

## What I Would Do Differently
- **STIX/TAXII Integration:** For a production environment, I would use the `taxii2-client` Python library to pull feeds directly from STIX/TAXII servers instead of relying on local JSON files.
- **SIEM Integration:** I would add a script that pulls the ingested IOCs from MISP and automatically generates Wazuh rules (like the ones in Lab 3) to block the traffic.

## Residual Risks
- The MISP API key is read from the `MISP_API_KEY` environment variable; the current implementation does not hard-code it in the Python source. Production use should additionally rely on a managed secret store, restricted API-key permissions, rotation and appropriate TLS validation.
- The intelligence briefing is based on a mock scenario. Real CTI requires human analysts to verify sources and context.

## Evidence and interpretation note

The intelligence briefing is synthetic training material. Its indicators, campaign name, actor references and confidence assessments must not be used as live threat intelligence or circulated as verified facts. The ingester's supported data format and API behaviour must be described from the current implementation; do not claim STIX/TAXII ingestion or automated SIEM blocking unless implemented and tested.

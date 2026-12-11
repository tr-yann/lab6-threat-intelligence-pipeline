# Lab 6: Threat Intelligence (CTI) Pipeline

🇬🇧 English Version (Scroll down for 🇫🇷 French Version)

## Business Problem
An organization's SOC is overwhelmed by raw alerts but lacks context. They are reacting to attacks instead of anticipating them. The CISO requires a Threat Intelligence capability to collect Indicators of Compromise (IOCs), structure them using open standards (STIX/TAXII), and generate actionable intelligence briefings for the security team and the board.

## Key Features
- **Threat Intelligence Platform:** A local MISP (Malware Information Sharing Platform) instance deployed via Docker.
- **Automated Ingestion:** A Python script that reads raw IOCs (IPs, hashes, domains) from a JSON file and pushes them to MISP via the API.
- **Intelligence Briefing:** A structured executive report translating technical IOCs into business risks and recommended defensive actions.
- **Framework Alignment:** Mapped to NIST CSF 2.0 (Identify, Detect) and ISO 27001 (Threat Intelligence A.5.7).

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: CTI architecture and the intelligence cycle.
- `03-put in placeation/`: Docker Compose, Python ingester, and sample IOCs.
- `04-operations/`: Runbook for intelligence gathering and sharing.
- `05-governance/`: Threat Intelligence Briefing template and example.

---

<details>
<summary><b>🇫🇷 Cliquez ici pour lire la version française</b></summary>

<br>

# Lab 6 : Pipeline de Renseignement sur les Menaces (CTI)

## Le Problème Métier
Le SOC d'une organisation est submergé par les alertes brutes mais manque de contexte. Il réagit aux attaques au lieu de les anticiper. Le CISO exige une capacité de renseignement sur les menaces (CTI) pour collecter les Indicateurs de Compromission (IOC), les structurer via des standards ouverts (STIX/TAXII) et générer des briefings de renseignement exploitables pour l'équipe de sécurité et le conseil d'administration.

## Fonctionnalités Clés
- **Plateforme de Renseignement :** Une instance locale de MISP (Malware Information Sharing Platform) déployée via Docker.
- **Ingestion Automatisée :** Un script Python qui lit les IOCs bruts (IPs, hashes, domaines) depuis un fichier JSON et les pousse vers MISP via l'API.
- **Briefing de Renseignement :** Un rapport exécutif structuré traduisant les IOCs techniques en risques métier et actions défensives recommandées.
- **Alignement avec les Frameworks :** Mappé à NIST CSF 2.0 (Identifier, Détecter) et ISO 27001 (Renseignement sur les menaces A.5.7).

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Architecture CTI et cycle du renseignement.
- `03-put in placeation/` : Docker Compose, ingéreur Python et IOCs d'exemple.
- `04-operations/` : Runbook pour la collecte et le partage de renseignements.
- `05-governance/` : Modèle et exemple de Briefing de Renseignement sur les Menaces.

</details>


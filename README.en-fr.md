# Lab 6: Threat Intelligence (CTI) Pipeline

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
An organization's SOC is overwhelmed by raw alerts but lacks context. They are reacting to attacks instead of anticipating them. The CISO requires a Threat Intelligence capability to validate Indicators of Compromise (IOCs), structure them as MISP events and attributes, and generate intelligence briefings for the security team and the board. STIX/TAXII interoperability is provided through MISP's supported export and feed integrations; the sample ingester itself creates MISP-native events.

## Key Features
- **Threat Intelligence Platform:** A local MISP (Malware Information Sharing Platform) instance deployed via Docker.
- **Automated Ingestion:** A Python script that reads raw IOCs (IPs, hashes, domains) from a JSON file and pushes them to MISP via the API.
- **Intelligence Briefing:** A structured executive report translating technical IOCs into business risks and recommended defensive actions.
- **Framework Alignment:** Mapped to NIST CSF 2.0 (Identify, Detect) and ISO 27001 (Threat Intelligence A.5.7).

## Run the local MISP lab

Follow [English](03-implementation/DEPLOYMENT.en.md) | [Français](03-implementation/DEPLOYMENT.fr.md) to prepare unique credentials and start the pinned MISP stack. Once MISP is healthy, create an API key for the lab account and run:

```bash
cd 03-implementation
export MISP_URL=http://localhost:8081
export MISP_API_KEY='<API key from the local MISP instance>'
python ioc_ingester.py
```

The example event remains private and unpublished. IOC detection export is disabled by default; set an individual IOC's to_ids field to true only after an analyst has validated it. Never use real or unverified indicators in a shared MISP instance.

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: CTI architecture and the intelligence cycle.
- `03-implementation/`: Docker Compose, Python ingester, and sample IOCs.
- `04-operations/`: Runbook for intelligence gathering and sharing.
- `05-governance/`: Threat Intelligence Briefing template and example.


## Authorised OSINT enrichment / Enrichissement OSINT autorisé

- [BBOT authorised attack-surface discovery (EN/FR)](docs/BBOT_AUTHORISED_OSINT.en-fr.md)

## Additional language resource / Ressource linguistique complémentaire

- [MISP deployment guide (EN)]([English](03-implementation/DEPLOYMENT.en.md) | [Français](03-implementation/DEPLOYMENT.fr.md))
- [Guide de déploiement MISP (FR)](03-implementation/DEPLOYMENT.fr.md)


---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 6 : Pipeline de Renseignement sur les Menaces (CTI)

## Le Problème Métier
Le SOC d'une organisation est submergé par les alertes brutes mais manque de contexte. Il réagit aux attaques au lieu de les anticiper. Le CISO exige une capacité de renseignement sur les menaces (CTI) pour valider les Indicateurs de Compromission (IOC), les structurer sous forme d'événements et d'attributs MISP et générer des briefings exploitables pour l'équipe de sécurité et le conseil d'administration. L'interopérabilité STIX/TAXII repose sur les fonctions d'export et d'intégration de flux prises en charge par MISP ; l'ingéreur de démonstration crée directement des événements au format MISP.

## Fonctionnalités Clés
- **Plateforme de Renseignement :** Une instance locale de MISP (Malware Information Sharing Platform) déployée via Docker.
- **Ingestion Automatisée :** Un script Python qui lit les IOCs bruts (IPs, hashes, domaines) depuis un fichier JSON et les pousse vers MISP via l'API.
- **Briefing de Renseignement :** Un rapport exécutif structuré traduisant les IOCs techniques en risques métier et actions défensives recommandées.
- **Alignement avec les Frameworks :** Mappé à NIST CSF 2.0 (Identifier, Détecter) et ISO 27001 (Renseignement sur les menaces A.5.7).

## Exécuter le lab MISP local

Suivre 03-implementation/DEPLOYMENT.fr.md pour générer des identifiants uniques et démarrer la pile MISP épinglée. Lorsque MISP est opérationnel, créer une clé API pour le compte du lab et exécuter :

```bash
cd 03-implementation
export MISP_URL=http://localhost:8081
export MISP_API_KEY="REMPLACER_PAR_LA_CLE_API_MISP"
python ioc_ingester.py
```

L'événement d'exemple reste privé et non publié. L'export des IOC vers les outils de détection est désactivé par défaut ; définir to_ids à true pour un IOC uniquement après validation par un analyste. Ne jamais utiliser des indicateurs réels ou non vérifiés dans une instance MISP partagée.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Architecture CTI et cycle du renseignement.
- `03-implementation/` : Docker Compose, ingéreur Python et IOCs d'exemple.
- `04-operations/` : Runbook pour la collecte et le partage de renseignements.
- `05-governance/` : Modèle et exemple de Briefing de Renseignement sur les Menaces.

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [cti governance and intelligence quality (EN/FR)](05-governance/cti-governance-and-intelligence-quality.en-fr.md)


## Scenario status / Statut du scénario

The MISP environment and IOC bundle are synthetic training material. Actor names, campaign descriptions and indicators are not verified threat intelligence and must not be used for live blocking, attribution or external sharing.

L’environnement MISP et le jeu d’IOC sont des supports pédagogiques synthétiques. Les noms d’acteurs, descriptions de campagnes et indicateurs ne constituent pas du renseignement vérifié et ne doivent pas être utilisés pour un blocage en production, une attribution ou un partage externe.

# BBOT authorised attack-surface discovery | EN / FR

## English

### Purpose in this portfolio
BBOT can support the threat-intelligence and exposure-management workflow by collecting externally observable asset relationships and discovery evidence. Use it as an enrichment source for Lab 6 (Threat Intelligence) and, after analyst validation, Lab 8 (Vulnerability Management) and Lab 10 (Cyber Diplomacy and Attribution).

### Authorisation and scope gates
- Obtain written authorisation from the asset owner before every scan. Record the owner, approved domains/IP ranges, purpose, dates, permitted modules, rate limits, exclusions and emergency contact.
- Use an explicit target allowlist. Do not infer permission over subsidiaries, suppliers, cloud tenants, third-party hosting, CDN infrastructure or adjacent domains.
- Start with passive-only collection. The BBOT documentation describes the passive preset/filter for subdomain enumeration; do not enable active port scanning, vulnerability checks, brute force, crawling or exploitation unless the signed rules of engagement explicitly authorise each activity.
- Configure strict scope and exclusions appropriate to the approved engagement. Review discovered third-party and out-of-scope assets before any follow-on activity.
- Store API keys in BBOT's local secrets configuration, never in Git. Redact personal data, tokens, internal hostnames and sensitive scan output before publication.

### Controlled workflow
1. Approve scope and rules of engagement.
2. Run a passive discovery exercise against an organisation-owned lab domain or a specifically authorised target.
3. Export JSON/CSV results and preserve scan name, timestamp, BBOT version, preset, configuration and target list.
4. Deduplicate and validate discoveries; distinguish observed assets from inferred relationships.
5. Assign confidence, ownership, business criticality and exposure status.
6. Create MISP intelligence records or vulnerability-management tickets only after analyst review. Do not automatically block or remediate assets based solely on a discovery result.

### Example command pattern
The following is a template only. Replace the placeholder solely with a domain explicitly listed in the signed authorisation. The passive filter is intentional; do not remove it for this exercise.

```bash
bbot -t <AUTHORISED_DOMAIN> -p subdomain-enum -rf passive
```

This command is not permission to scan any domain. Confirm the installed BBOT version and its current CLI documentation before use. Preserve the exact command and configuration in the exercise record.

### Acceptance evidence
- Signed scope and rules of engagement.
- BBOT version, preset, configuration and scan metadata.
- Sanitised output and analyst validation record.
- False-positive, stale-asset and out-of-scope review.
- MISP/ticket references and documented disposition.
- No unauthorised active scans or automated destructive actions.

## Français

### Finalité dans ce portfolio
BBOT peut enrichir le processus de renseignement sur les menaces et de gestion de l'exposition en collectant les relations entre actifs observables depuis l'extérieur. Il complète le Lab 6 (Renseignement sur les menaces) et, après validation par un analyste, les Labs 8 (Gestion des vulnérabilités) et 10 (Cyberdiplomatie et attribution).

### Autorisation et périmètre
- Obtenir une autorisation écrite du propriétaire des actifs avant chaque scan. Consigner le propriétaire, les domaines/plages IP autorisés, l'objectif, les dates, les modules permis, les limites de débit, les exclusions et le contact d'urgence.
- Utiliser une liste explicite de cibles autorisées. Ne pas déduire une autorisation concernant les filiales, fournisseurs, tenants cloud, hébergeurs tiers, CDN ou domaines voisins.
- Commencer par une collecte passive uniquement. La documentation BBOT décrit un filtre passif pour l'énumération de sous-domaines ; ne pas activer le scan de ports, les vérifications de vulnérabilités, le brute force, le crawl ou l'exploitation sans autorisation explicite dans les règles d'engagement signées.
- Configurer le périmètre strict et les exclusions adaptés à la mission. Examiner les actifs tiers et hors périmètre avant toute action complémentaire.
- Conserver les clés API dans la configuration locale des secrets BBOT, jamais dans Git. Expurger les données personnelles, jetons, noms d'hôtes internes et résultats sensibles avant publication.

### Processus contrôlé
1. Approuver le périmètre et les règles d'engagement.
2. Effectuer une collecte passive sur un domaine de laboratoire appartenant à l'organisation ou une cible expressément autorisée.
3. Exporter les résultats JSON/CSV et conserver le nom du scan, l'horodatage, la version BBOT, le preset, la configuration et la liste des cibles.
4. Dédupliquer et valider les découvertes ; distinguer les actifs observés des relations inférées.
5. Attribuer un niveau de confiance, un propriétaire, une criticité métier et un état d'exposition.
6. Créer des enregistrements MISP ou tickets de vulnérabilité uniquement après revue analyste. Ne pas bloquer ni remédier automatiquement sur la seule base d'une découverte.

### Modèle de commande
Le modèle ci-dessous est indicatif. Remplacer le paramètre uniquement par un domaine explicitement couvert par l'autorisation signée. Le filtre passif est intentionnel et ne doit pas être supprimé pour cet exercice.

```bash
bbot -t <DOMAINE_AUTORISE> -p subdomain-enum -rf passive
```

Cette commande ne constitue pas une autorisation de scanner un domaine quelconque. Vérifier la version installée de BBOT et sa documentation CLI actuelle avant utilisation. Conserver la commande et la configuration exactes dans le dossier de preuves.

### Éléments probants d'acceptation
- Périmètre et règles d'engagement signés.
- Version BBOT, preset, configuration et métadonnées du scan.
- Résultats assainis et validation analyste.
- Revue des faux positifs, actifs obsolètes et éléments hors périmètre.
- Références MISP/tickets et décision documentée.
- Absence de scan actif non autorisé ou d'action destructive automatisée.

## References
- [BBOT official documentation](https://www.blacklanternsecurity.com/bbot/Stable/)
- [BBOT configuration and scope](https://www.blacklanternsecurity.com/bbot/Stable/scanning/configuration/)

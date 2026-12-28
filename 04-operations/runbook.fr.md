[Read in English](runbook_en.md) | Version Française

# Runbook opérationnel : renseignement sur les menaces

## 1. Collecte et qualification
- Examiner les sources OSINT approuvées, avis fournisseurs et notifications ISAC selon les besoins en renseignement.
- Valider la fiabilité de la source, la date, les restrictions de diffusion, le type d'indicateur et le contexte avant ingestion.
- Exécuter `python ioc_ingester.py` uniquement avec le fichier d'entrée approuvé et l'instance MISP configurée. Examiner l'événement et les attributs proposés avant tout partage.
- Considérer les niveaux de menace MISP comme des évaluations au niveau de l'événement, et non comme une gravité ou une attribution vérifiée de manière indépendante.

## 2. Partage interne et externe
- Le dépôt n'implémente pas de flux MISP-Wazuh STIX/TAXII en direct ni de blocage automatisé par pare-feu. L'export, le transfert et l'ingestion SIEM nécessitent des intégrations configurées et testées séparément.
- Ne partager les indicateurs avec les équipes internes qu'après revue par un analyste, avec source, confiance, expiration, analyse des faux positifs et marquages de diffusion.
- Ne partager à l'extérieur que dans le cadre d'un dispositif approuvé, d'une base juridique applicable et des restrictions TLP. Retirer les données personnelles, sensibles ou non vérifiées.

## 3. Maintenance des outils et preuves
- Renouveler les clés API conformément à la politique de gestion des secrets de l'organisation et immédiatement après toute suspicion d'exposition ; un cycle fixe de 90 jours relève d'un choix interne et non d'une exigence universelle.
- Sauvegarder les données MISP selon la criticité métier, les objectifs de reprise et les exigences approuvées de conservation ; tester la restauration.
- Conserver les références sources, journaux d'ingestion, identifiants d'événements MISP, décisions de revue et registres de partage.
- Ne pas utiliser les indicateurs synthétiques des briefings comme listes de blocage opérationnelles.
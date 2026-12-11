[🇬🇧 Read in English](runbook_en.md) | 🇫🇷 Version Française

# Runbook Opérationnel : Renseignement sur les Menaces

## 1. Opérations Quotidiennes
- Surveiller les flux OSINT et les notifications des ISAC pour détecter de nouvelles campagnes.
- Exécuter `python ioc_ingester.py` pour pousser les nouveaux IOCs dans MISP.
- Examiner le tableau de bord MISP pour les événements de haute gravité (Niveau de menace 1 ou 2).

## 2. Partage de Renseignement
- **Interne :** Exporter les événements MISP au format STIX 2.1 et les envoyer au SIEM (Wazuh) pour un blocage automatisé.
- **Externe :** Partager les IOCs nettoyés avec les pairs du secteur via l'ISAC local, en respectant les marquages TLP (Traffic Light Protocol).

## 3. Maintenance des Outils
- Les clés API MISP doivent être renouvelées tous les 90 jours.
- La base de données MISP doit être sauvegardée chaque semaine.


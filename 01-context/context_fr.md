[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Pipeline de Renseignement sur les Menaces

## Le Problème Métier
Le Centre Opérationnel de Sécurité (SOC) de l'entreprise est réactif. Il voit un pare-feu bloquer une IP, mais il ne sait pas qui est derrière, quel malware est utilisé, ou si l'attaque fait partie d'une campagne plus large. La direction exige une défense proactive.

## Contraintes Réglementaires et de Conformité
- **NIST CSF 2.0** : ID.RA-01 (Les vulnérabilités et menaces sont identifiées) et DE.AE-02 (Les événements potentiellement indésirables sont analysés pour comprendre les cibles d'attaque).
- **ISO 27001:2022 A.5.7** : Renseignement sur les menaces (Les informations relatives aux menaces doivent être collectées et analysées).
- **NIS2** : Exige une compréhension du paysage des menaces pour les entités critiques.

## Critères de Succès
1. **Plateforme :** Une instance MISP fonctionnelle tournant localement.
2. **Automatisation :** Un script Python qui ingère un fichier JSON de données de menace et le formate pour MISP.
3. **Livrable Actionnable :** Un briefing de renseignement en markdown qui répond à trois questions : Quelle est la menace ? Pourquoi cela nous concerne-t-il ? Que devons-nous faire ?


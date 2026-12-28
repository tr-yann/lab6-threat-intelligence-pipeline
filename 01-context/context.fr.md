[Read in English](context_en.md) | Version Française

# Contexte : Pipeline de renseignement sur les menaces

## Problématique métier
Le centre opérationnel de sécurité (SOC) reçoit des alertes et bloque des infrastructures malveillantes, mais les analystes ont besoin de contexte pour comprendre l'activité, évaluer le niveau de confiance et déterminer si un indicateur est lié à une campagne plus vaste. La direction attend un renseignement qui facilite des décisions défensives priorisées, plutôt qu'une liste brute d'indicateurs.

## Contexte réglementaire et conformité
- **NIST CSF 2.0 :** ID.RA-01 soutient l'identification et la consignation des vulnérabilités et des menaces ; DE.AE-02 soutient l'analyse des événements potentiellement préjudiciables.
- **ISO/IEC 27001:2022, annexe A.5.7 :** les renseignements sur les menaces doivent être collectés et analysés.
- **NIS2, article 21 :** une capacité structurée de renseignement sur les menaces peut contribuer à l'analyse des risques et aux politiques de sécurité des systèmes d'information lorsque NIS2 s'applique. NIS2 n'impose ni MISP ni une plateforme autonome de renseignement sur les menaces.

## Critères de réussite
1. **Plateforme :** une instance MISP fonctionne localement pour le lab.
2. **Automatisation :** un script Python ingère un fichier JSON de données sur les menaces, valide et normalise son contenu, puis formate les enregistrements pris en charge pour MISP.
3. **Livrable exploitable :** un briefing explique la menace, sa pertinence pour l'organisation, le niveau de confiance et les limites des informations, ainsi que les mesures défensives recommandées.


Il s'agit d'un exercice de formation et de portfolio. L'organisation, les données sur les menaces et les références à des campagnes sont illustratives ; aucune analyse de renseignement opérationnelle ni aucun déploiement réel ne sont revendiqués.

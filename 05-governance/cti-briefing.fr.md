# Briefing de renseignement : Opération Silent Shadow

**Date :** 11 décembre 2026  
**Classification :** TLP:AMBER (diffusion limitée à la communauté de partage autorisée)  
**Préparé par :** Analyste en renseignement sur les menaces

> **Scénario de formation :** ce briefing est entièrement fictif. Le nom de campagne, l'attribution, le récit et les indicateurs sont synthétiques. Ils ne constituent pas du renseignement vérifié et ne doivent pas être utilisés pour le blocage, la chasse, la diffusion externe ou l'attribution d'un incident.

## 1. Résumé exécutif
Cet exercice modélise un signalement fictif de spearphishing visant des institutions financières en Europe. Le scénario utilise une allégation non vérifiée d'activité associée à APT29 afin de s'exercer à l'évaluation du niveau de confiance. Aucune attribution n'est formulée. Un indicateur ou un chevauchement d'infrastructure ne suffit pas à identifier un acteur.

## 2. Indicateurs synthétiques
Les valeurs suivantes sont des exemples réservés ou des espaces réservés non opérationnels :
- **Adresse IPv4 d'exemple :** `198.51.100.45` (plage documentaire TEST-NET-2 ; pas un indicateur C2 actif).
- **Domaine d'exemple :** `secure-finance-portal.example` (espace de noms réservé aux exemples ; pas un domaine de phishing actif).
- **SHA-256 d'exemple :** `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empreinte d'un fichier vide ; pas une preuve de logiciel malveillant).

Ne pas soumettre ces valeurs à des listes de blocage de production ni les présenter comme des indicateurs collectés lors d'une campagne réelle.

## 3. Impact métier illustratif
Une campagne réelle comparable pourrait entraîner des conséquences réglementaires, réputationnelles et opérationnelles. Les obligations effectives dépendent de l'entité concernée, du traitement, des faits de l'incident, du champ juridique et des seuils de déclaration applicables. Une attaque de phishing n'entraîne pas automatiquement des amendes au titre du RGPD ou de DORA.

## 4. Actions d'exercice
- Valider tout indicateur réel à partir de sources faisant autorité et de la télémétrie interne avant toute mesure de confinement.
- Préserver la source, l'heure de collecte, le niveau de confiance, le contexte, l'expiration et la revue des faux positifs.
- Ne pas bloquer ni imposer une réinitialisation de mot de passe au seul motif qu'un utilisateur a rencontré un domaine non vérifié. Confirmer l'interaction, la saisie d'identifiants ou la compromission et suivre le processus d'incident.
- Examiner les contrôles d'authentification des courriels, notamment SPF, DKIM et DMARC, selon un plan de déploiement progressif.
- Consigner les décisions et preuves comme résultats synthétiques de l'exercice.

Ce briefing est un support de formation des analystes, et non un rapport de menace opérationnel.
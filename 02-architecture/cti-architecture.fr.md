[Read in English](cti-architecture_en.md) | Version Française

# Architecture du renseignement sur les menaces

## 1. Cycle du renseignement
Le renseignement sur les menaces est un processus structuré, et non une simple liste d'adresses IP suspectes. Cette architecture suit un cycle opérationnel :
1. **Orientation :** définir les besoins en renseignement de l'organisation et les menaces prioritaires (par exemple, les activités de rançongiciel touchant son secteur).
2. **Collecte :** recueillir des données pertinentes auprès de sources OSINT, de flux commerciaux et de communautés de partage d'informations, dans le respect des conditions d'utilisation et des restrictions de diffusion.
3. **Traitement :** valider, dédupliquer et normaliser les données brutes dans des formats structurés tels que STIX 2.1 ou JSON.
4. **Analyse :** évaluer le contexte, la fiabilité de la source, le niveau de confiance de l'indicateur, sa pertinence et les autres explications possibles. Ne pas attribuer une activité à un acteur sur la seule base d'un indicateur.
5. **Diffusion :** partager des renseignements dûment expurgés avec les équipes défensives et les décideurs, en appliquant les marquages de diffusion et le principe du besoin d'en connaître.

## 2. Conception des composants

### MISP (plateforme)
- **Rôle :** plateforme open source de collecte, de corrélation, d'analyse et de partage d'informations et d'indicateurs de menace.
- **Pourquoi MISP ?** la plateforme propose la gestion d'événements, des taxonomies, des galaxies, des listes d'avertissement et des contrôles de partage. Elle permet notamment des correspondances avec MITRE ATT&CK lorsque cela est pertinent ; elle ne garantit ni la fiabilité d'un indicateur ni le caractère définitif d'une attribution.

### Python (ingestion)
- **Rôle :** ingestion contrôlée des données. Le script valide les entrées, normalise les indicateurs pris en charge et se connecte à l'API MISP pour créer un événement et y ajouter des attributs tels que des adresses IP, des domaines ou des empreintes de fichiers.
- **Garde-fous :** rejeter les entrées mal formées, conserver les références aux sources et les horodatages, éviter les doublons et ne pas publier d'indicateurs sensibles ou non vérifiés sans revue.

### Briefing de renseignement
- **Rôle :** transformer les observations techniques en décisions. Le briefing explique les faits établis, les incertitudes restantes, la pertinence des informations et les mesures défensives proportionnées recommandées.

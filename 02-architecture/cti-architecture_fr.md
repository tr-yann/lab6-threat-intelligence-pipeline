[🇬🇧 Read in English](cti-architecture_en.md) | 🇫🇷 Version Française

# Architecture du Renseignement sur les Menaces

## 1. Le Cycle du Renseignement
Le renseignement sur les menaces n'est pas seulement une liste de mauvaises IPs. C'est un processus. Notre architecture suit le cycle de renseignement standard :
1. **Direction :** La direction définit quelles menaces sont importantes (ex: rançongiciels ciblant le secteur financier).
2. **Collecte :** Rassembler des données brutes (IOCs) depuis l'OSINT, des flux commerciaux et des ISACs.
3. **Traitement :** Formater les données brutes dans un format structuré (STIX/JSON) pour que les machines puissent les lire.
4. **Analyse :** Ajouter du contexte. Cette IP est-elle un acteur étatique connu ou un simple script kiddie ?
5. **Diffusion :** Partager le renseignement avec le SOC pour le blocage et avec le Conseil pour la gestion des risques.

## 2. Conception des Composants

### MISP (Plateforme)
- **Rôle :** Le référentiel central pour les IOCs et les événements de menace.
- **Pourquoi MISP ?** C'est le standard mondial pour le partage de menaces. Il structure automatiquement les données en taxonomies (ex: MITRE ATT&CK, code de l'Amirauté pour la fiabilité des sources).

### Python (Ingéreur)
- **Rôle :** Automatisation. Au lieu que les analystes saisissent manuellement les IPs dans MISP, le script Python se connecte à l'API MISP, crée un "Événement" (un incident ou une campagne) et y attache des "Attributs" (les IOCs spécifiques comme les IPs, domaines ou hashes de fichiers).

### Le Livrable (Briefing)
- **Rôle :** Traduire les données machines en décisions humaines. Le briefing indique au SOC quoi bloquer et indique au CISO quel est l'impact métier.


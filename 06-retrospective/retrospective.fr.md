[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 6

## Ce qui a bien fonctionné
- **Cycle du renseignement :** La structuration du lab autour de l'orientation, de la collecte, du traitement, de l'analyse et de la diffusion illustre une approche CTI fondée sur les processus. Cet exercice ne démontre pas une capacité opérationnelle de renseignement et ne valide pas les indicateurs fictifs.
- **Automatisation API :** Écrire le script Python pour interagir avec l'API MISP a montré comment éliminer la saisie manuelle des données, qui est un goulot d'étranglement majeur dans les opérations SOC.

## Ce que je ferais différemment
- **Intégration STIX/TAXII :** Pour un environnement de production, j'utiliserais la bibliothèque Python `taxii2-client` pour tirer les flux directement depuis des serveurs STIX/TAXII au lieu de me fier à des fichiers JSON locaux.
- **Intégration SIEM :** J'ajouterais un script qui extrait les IOCs ingérés de MISP et génère automatiquement des règles Wazuh (comme celles du Lab 3) pour bloquer le trafic.

## Risques Résiduels
- La clé API MISP est lue depuis la variable d'environnement `MISP_API_KEY` ; l'implémentation actuelle ne la code pas en dur dans le source Python. En production, il convient également d'utiliser un gestionnaire de secrets, des permissions API limitées, une rotation et une validation TLS appropriée.
- Le briefing de renseignement est basé sur un scénario fictif. Le CTI réel nécessite des analystes humains pour vérifier les sources et le contexte.

## Note sur les preuves et l'interprétation

Le briefing de renseignement est un support de formation synthétique. Ses indicateurs, nom de campagne, références à un acteur et évaluations de confiance ne doivent pas être utilisés comme renseignement opérationnel ni diffusés comme des faits vérifiés. Décrire le format de données et le comportement API de l'ingesteur à partir de l'implémentation actuelle ; ne pas revendiquer l'ingestion STIX/TAXII ni le blocage automatisé dans le SIEM sans implémentation et test.

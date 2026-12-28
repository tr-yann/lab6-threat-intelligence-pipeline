[Read in English](measurable-results_en.md) | Version française

# Résultats de validation et éléments probants

## État des preuves

Aucun résultat quantitatif de performance, de conformité, de réduction du risque, de détection ou d'économie n'est revendiqué tant que l'exercice concerné n'a pas été exécuté et que les preuves correspondantes n'ont pas été collectées. Un objectif de conception ou un scénario illustratif ne doit pas être présenté comme un résultat observé.

| Mesure | Statut | Preuve attendue |
|---|---|---|
| Validation fonctionnelle | Exécution en attente | Commande de test, sortie datée, rapport |
| Validation de sécurité | Exécution en attente | Outil/version, configuration, constats et traitement |
| Performance opérationnelle | Non mesurée | Charge définie, méthode reproductible, observations brutes |
| Couverture gouvernance/contrôles | Cartographie de conception uniquement | Source et version du référentiel, justification, validation |

## Procédure de reproduction

Pour chaque exécution, consigner :
- le SHA du commit et la branche ;
- la date, l'environnement et les versions des outils ;
- les commandes exactes et la configuration ;
- le code de retour et la sortie non modifiée ;
- les écarts, exceptions et limites connues.

Stocker les sorties assainies dans `evidence/`. Ne jamais versionner d'identifiants, de données personnelles, de journaux de production, d'indicateurs actifs ou de détails sensibles d'infrastructure non expurgés.

## Interprétation et limites

Un contrôle automatisé réussi ne valide que les vérifications effectivement exécutées. Il ne démontre ni conformité réglementaire, ni certification, ni assurance d'audit, ni aptitude à la production, ni efficacité en environnement réel. Les correspondances avec les référentiels sont des aides à l'analyse et doivent être vérifiées à partir des textes officiels à jour et du périmètre réel de l'organisation.

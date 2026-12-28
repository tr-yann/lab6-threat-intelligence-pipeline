# CTI governance and intelligence quality

**Status:** Illustrative portfolio artefact. Indicators and scenarios must be validated before operational use.

## Intelligence requirements
Each intelligence requirement should identify the decision it supports, consumer, priority, collection scope, review date and dissemination restrictions. Examples: exposure of a critical service to a relevant campaign; exploitation affecting a named technology; sector-specific targeting; supplier compromise.

## Lifecycle controls
| Stage | Control | Evidence |
|---|---|---|
| Direction | Approved intelligence requirements and priority | Requirements register |
| Collection | Lawful, authorised sources and handling rules | Source register and collection record |
| Processing | Normalisation, deduplication and provenance retention | Processing log |
| Analysis | Confidence, alternative hypotheses and business relevance | Analytic note |
| Dissemination | Audience, classification, caveats and action requested | Intelligence product |
| Feedback | Consumer usefulness and requirement review | Feedback record |

## Indicator handling
Record indicator type, value, source, first/last seen, confidence, validity period, context, handling restrictions and analyst disposition. Do not equate an indicator with proof of compromise. Keep detection/export disabled until an analyst validates the indicator and confirms that its use is appropriate for the receiving environment.

## Executive reporting
Report the threat, affected business services, exposure evidence, confidence, potential impact, defensive action, accountable owner and decision required. Separate observed facts from assessment and recommendation.

## Quality assurance
- Source provenance and timestamp retained.
- Confidence and uncertainty explained.
- False-positive and benign-use checks recorded.
- Expiry and revocation process defined.
- Sharing restrictions and privacy obligations respected.
- Actionable feedback captured.

## Metrics
Requirement coverage; time from validated intelligence to decision; proportion of indicators with provenance and expiry; consumer-rated usefulness; false-positive rate where measurable. Define denominators and avoid vanity counts.


---

# Gouvernance CTI et qualité du renseignement

**Statut :** livrable illustratif de portfolio. Les indicateurs et scénarios doivent être validés avant tout usage opérationnel.

## Besoins en renseignement
Chaque besoin doit préciser la décision qu'il soutient, le destinataire, la priorité, le périmètre de collecte, la date de revue et les restrictions de diffusion. Exemples : exposition d'un service critique à une campagne pertinente ; exploitation affectant une technologie identifiée ; ciblage sectoriel ; compromission d'un fournisseur.

## Contrôles du cycle de renseignement
| Étape | Contrôle | Preuve |
|---|---|---|
| Orientation | Besoins approuvés et priorisés | Registre des besoins |
| Collecte | Sources licites et autorisées, règles de traitement | Registre des sources et collecte |
| Traitement | Normalisation, déduplication et conservation de la provenance | Journal de traitement |
| Analyse | Confiance, hypothèses alternatives et pertinence métier | Note analytique |
| Diffusion | Audience, classification, réserves et action attendue | Produit de renseignement |
| Retour | Utilité pour le destinataire et revue du besoin | Registre de retour |

## Traitement des indicateurs
Consigner type, valeur, source, première/dernière observation, confiance, période de validité, contexte, restrictions et décision de l'analyste. Un indicateur ne prouve pas à lui seul une compromission. Garder la détection/l'export désactivé jusqu'à validation par un analyste et confirmation de l'adéquation à l'environnement destinataire.

## Reporting exécutif
Présenter la menace, les services métier concernés, les preuves d'exposition, le niveau de confiance, l'impact potentiel, l'action défensive, le responsable et la décision attendue. Distinguer faits observés, évaluation et recommandation.

## Assurance qualité
- Provenance et horodatage conservés.
- Confiance et incertitude expliquées.
- Vérification des faux positifs et usages légitimes documentée.
- Expiration et révocation définies.
- Restrictions de partage et obligations de confidentialité respectées.
- Retour sur l'actionnabilité recueilli.

## Indicateurs
Couverture des besoins ; délai entre renseignement validé et décision ; part des indicateurs avec provenance et échéance ; utilité évaluée par les destinataires ; taux de faux positifs lorsqu'il est mesurable. Définir les dénominateurs et éviter les volumes sans signification.


## Detection-enablement quality gate / Seuil de qualité avant activation en détection

### English

An IOC remains non-detection by default. Setting MISP attribute to_ids=true now requires all three conditions: an integer confidence score from 70 to 100, a non-empty source reference and an explicit analyst_reviewed=true attestation. Confidence is preserved in the attribute comment alongside source provenance and review status. Invalid confidence types, including booleans, are rejected.

This is a governance gate, not a calibrated probability. The score is an analyst assessment and must be supported by source reliability, corroboration, recency, context and false-positive considerations. A high score alone does not establish maliciousness. The training bundle uses a fictional actor label and reserved .test domain; no real-world attribution or indicator is asserted.

### Français

Un IOC reste désactivé pour la détection par défaut. Le passage de l'attribut MISP à to_ids=true exige désormais trois conditions cumulatives : un score de confiance entier compris entre 70 et 100, une référence de source non vide et une attestation explicite analyst_reviewed=true. Le score est conservé dans le commentaire de l'attribut avec la provenance de la source et l'état de la revue. Les types de confiance invalides, y compris les booléens, sont rejetés.

Il s'agit d'un seuil de gouvernance, et non d'une probabilité calibrée. Le score constitue une appréciation d'analyste qui doit s'appuyer sur la fiabilité de la source, la corroboration, la récence, le contexte et l'analyse des faux positifs. Un score élevé ne suffit pas à établir le caractère malveillant. Le jeu d'entraînement utilise un acteur fictif et un domaine réservé en .test ; aucune attribution ni aucun indicateur réel ne sont revendiqués.

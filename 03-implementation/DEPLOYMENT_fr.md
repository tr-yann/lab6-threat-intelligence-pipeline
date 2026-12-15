# Déploiement de MISP avec Docker

Ce lab utilise le projet officiel MISP Docker plutôt qu'une image tierce historique. L'instantané Compose provient du dépôt MISP Docker au commit `79320dd70f6e3e3de5c3ebd80d5211a4caef622d` ; les tags des images Core et Modules sont respectivement épinglés sur `v3.0.0` et `v3.1.7`.

## Préparation

```bash
cd 03-implementation
cp .env.example .env
chmod 600 .env
```

Remplacer chaque valeur `CHANGE_ME` par un secret aléatoire unique avant le démarrage. Ne jamais committer le fichier `.env`. Les seuls ports publiés dans l'exemple sont liés à loopback : HTTP sur `127.0.0.1:8081` et HTTPS sur `127.0.0.1:8443`.

## Démarrage

```bash
docker compose pull
docker compose up -d
docker compose ps
```

La première initialisation peut prendre plusieurs minutes. Attendre que le contrôle de santé du cœur MISP indique un état sain avant d'utiliser l'API. Consulter les journaux des conteneurs si le cœur ne devient pas sain.

## Ingestion via l'API

Récupérer une clé API depuis le compte administrateur MISP et définir `MISP_URL` et `MISP_API_KEY` dans l'environnement shell utilisé pour exécuter `ioc_ingester.py`. Utiliser HTTPS avec un certificat de confiance pour tout déploiement non limité à loopback. L'ingesteur refuse les connexions HTTP hors loopback et le contournement de la vérification TLS.

```bash
export MISP_URL=http://localhost:8081
export MISP_API_KEY='<clé API MISP>'
python ioc_ingester.py
```

HTTP est autorisé uniquement parce que ce point de terminaison est lié à loopback. Pour tout déploiement non local, utiliser HTTPS avec un certificat de confiance ; ne pas désactiver la vérification du certificat pour contourner une erreur.

## Sécurité et périmètre

- La pile est destinée à un environnement local de formation, et non à un déploiement de production.
- Maintenir l'hôte Docker à jour et limiter l'accès au répertoire du projet.
- Stocker la clé API hors du dépôt et la renouveler si elle est exposée.
- La distribution des événements MISP est définie sur privée dans l'ingesteur. Vérifier les paramètres de partage et de synchronisation avant d'importer de véritables renseignements sur les menaces.
- Ne jamais soumettre d'indicateurs privés, personnels ou non vérifiés à une instance MISP partagée.
- Ce lab ne peut être considéré comme vérifié en exécution qu'après que les services sont devenus sains sur un hôte Docker et qu'un événement API a été ingéré avec succès.
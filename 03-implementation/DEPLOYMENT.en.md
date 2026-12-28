# MISP Docker deployment

This lab uses the official MISP Docker project rather than the legacy third-party image. The Compose snapshot was taken from the MISP Docker repository at commit 79320dd70f6e3e3de5c3ebd80d5211a4caef622d; its core and modules image tags are pinned to v3.0.0 and v3.1.7 respectively.

## Prepare

```bash
cd 03-implementation
cp .env.example .env
chmod 600 .env
```

Replace every CHANGE_ME value with a unique random secret before starting. Do not commit .env. The sample publishes only loopback ports: HTTP at 127.0.0.1:8081 and HTTPS at 127.0.0.1:8443.

## Start

```bash
docker compose pull
docker compose up -d
docker compose ps
```

The first initialization can take several minutes. Wait until the MISP core health check is healthy before using the API. Review container logs if the core does not become healthy.

## API ingestion

Obtain an API key from the MISP administrator account and set MISP_URL and MISP_API_KEY in the shell environment used to run ioc_ingester.py. Use HTTPS with a trusted certificate for any non-loopback deployment. The ingester refuses non-loopback HTTP and TLS verification bypass.

```bash
export MISP_URL=http://localhost:8081
export MISP_API_KEY='<API key from MISP>'
python ioc_ingester.py
```

HTTP is permitted only because this endpoint is bound to loopback. For any non-loopback deployment, use HTTPS with a trusted certificate; do not disable certificate verification to work around certificate errors.

## Continuous integration runtime check

The repository CI validates the Compose configuration and starts the pinned stack with ephemeral credentials. It waits for the MISP core health check and probes the local web login route. This verifies container startup and web reachability in the CI runner; it does not prove a production deployment, external feed synchronisation or ingestion into a separately operated MISP instance. The Python tests separately validate IOC conversion and the authenticated API request contract.

## Security and scope

- The stack is intended for a local training environment, not production deployment.
- Keep the Docker host patched and restrict access to the project directory.
- The API key must be stored outside the repository and rotated if exposed.
- MISP event distribution is set to private in the ingester. Validate sharing and synchronisation settings before importing any real threat intelligence.
- Never submit private, personal or unverified indicators to a shared MISP instance.
- This lab has not been runtime-verified until the services become healthy on a Docker host and an API event is successfully ingested.

"""Validate and ingest a local IOC bundle into a MISP instance.

TLS certificate verification is enabled by default. Supply MISP_URL and
MISP_API_KEY through the environment; never commit production credentials.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

import requests

REQUEST_TIMEOUT = 15
ALLOWED_IOC_TYPES = {
    "ip-dst", "ip-src", "domain", "hostname", "url", "md5", "sha1", "sha256"
}


def build_misp_event(intel_data: dict[str, Any]) -> dict[str, Any]:
    """Convert the lab's IOC JSON structure into a MISP Event payload."""
    event_name = intel_data.get("event_name")
    threat_actor = intel_data.get("threat_actor")
    iocs = intel_data.get("iocs")
    if not isinstance(event_name, str) or not event_name.strip():
        raise ValueError("event_name must be a non-empty string.")
    if not isinstance(threat_actor, str) or not threat_actor.strip():
        raise ValueError("threat_actor must be a non-empty string.")
    if not isinstance(iocs, list) or not iocs:
        raise ValueError("iocs must be a non-empty list.")

    attributes = []
    for index, ioc in enumerate(iocs):
        if not isinstance(ioc, dict):
            raise ValueError(f"IOC at index {index} must be an object.")
        ioc_type, value = ioc.get("type"), ioc.get("value")
        if ioc_type not in ALLOWED_IOC_TYPES:
            raise ValueError(f"Unsupported IOC type at index {index}: {ioc_type!r}.")
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"IOC value at index {index} must be non-empty.")
        attributes.append({
            "type": ioc_type,
            "value": value.strip(),
            "category": "Network activity" if ioc_type in {
                "ip-dst", "ip-src", "domain", "hostname", "url"
            } else "Payload delivery",
            "to_ids": True,
            "comment": str(ioc.get("comment", "")),
        })

    return {
        "Event": {
            "info": f"CTI: {event_name.strip()} - {threat_actor.strip()}",
            "distribution": "0",
            "threat_level_id": "1",
            "analysis": "2",
            "Attribute": attributes,
        }
    }


def create_misp_event(
    ioc_file: str | Path,
    misp_url: str | None = None,
    api_key: str | None = None,
    verify_tls: bool = True,
) -> str:
    """Submit validated IOCs to MISP and return the created event ID."""
    base_url = (misp_url or os.getenv("MISP_URL", "")).rstrip("/")
    key = api_key or os.getenv("MISP_API_KEY")
    if not base_url.startswith("https://") and not base_url.startswith("http://localhost"):
        raise ValueError("MISP_URL must use HTTPS (HTTP is allowed only for localhost).")
    if not key:
        raise RuntimeError("Set MISP_API_KEY in the environment.")

    with Path(ioc_file).open(encoding="utf-8") as stream:
        intel_data = json.load(stream)
    payload = build_misp_event(intel_data)

    response = requests.post(
        f"{base_url}/events",
        headers={
            "Authorization": key,
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=REQUEST_TIMEOUT,
        verify=verify_tls,
    )
    response.raise_for_status()
    result = response.json()
    event_id = result.get("Event", {}).get("id") if isinstance(result, dict) else None
    if not event_id:
        raise RuntimeError("MISP response did not contain Event.id.")
    return str(event_id)


if __name__ == "__main__":
    try:
        event_id = create_misp_event("mock_iocs.json")
    except (OSError, ValueError, RuntimeError, requests.RequestException) as exc:
        print(f"ERROR: CTI ingestion failed: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"SUCCESS: Threat intelligence ingested. Event ID: {event_id}")

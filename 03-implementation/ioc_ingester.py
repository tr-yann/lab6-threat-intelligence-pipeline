"""Validate and ingest a local IOC bundle into a MISP instance.

TLS certificate verification is enabled by default. Supply MISP_URL and
MISP_API_KEY through the environment; never commit production credentials.
"""
from __future__ import annotations

import ipaddress
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit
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
        value = value.strip()
        try:
            if ioc_type in {"ip-dst", "ip-src"}:
                ipaddress.ip_address(value)
            elif ioc_type in {"md5", "sha1", "sha256"}:
                expected_length = {"md5": 32, "sha1": 40, "sha256": 64}[ioc_type]
                if not re.fullmatch(r"[A-Fa-f0-9]+", value) or len(value) != expected_length:
                    raise ValueError("invalid digest")
            elif ioc_type in {"domain", "hostname"}:
                candidate = value.rstrip(".")
                if not candidate or len(candidate) > 253 or not all(
                    re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?", label)
                    for label in candidate.split(".")
                ):
                    raise ValueError("invalid hostname")
            elif ioc_type == "url":
                parsed = urlsplit(value)
                if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password:
                    raise ValueError("invalid URL")
        except ValueError as exc:
            raise ValueError(f"Invalid {ioc_type} IOC at index {index}: {value!r}.") from exc
        to_ids = ioc.get("to_ids", False)
        if not isinstance(to_ids, bool):
            raise ValueError(f"IOC to_ids at index {index} must be a boolean.")
        confidence = ioc.get("confidence", 0)
        if isinstance(confidence, bool) or not isinstance(confidence, int) or not 0 <= confidence <= 100:
            raise ValueError(f"IOC confidence at index {index} must be an integer from 0 to 100.")
        source_reference = ioc.get("source_reference", "")
        if not isinstance(source_reference, str) or len(source_reference) > 2048:
            raise ValueError(f"IOC source_reference at index {index} must be a string of at most 2048 characters.")
        analyst_reviewed = ioc.get("analyst_reviewed", False)
        if not isinstance(analyst_reviewed, bool):
            raise ValueError(f"IOC analyst_reviewed at index {index} must be a boolean.")
        if to_ids and (confidence < 70 or not source_reference.strip() or not analyst_reviewed):
            raise ValueError(
                f"IOC at index {index} cannot be enabled for detection without confidence >= 70, "
                "a source reference and explicit analyst review."
            )
        provenance = (
            f"CTI confidence={confidence}/100; "
            f"source_reference={source_reference.strip() or 'not supplied'}; "
            f"analyst_reviewed={str(analyst_reviewed).lower()}"
        )
        comment = str(ioc.get("comment", "")).strip()
        combined_comment = f"{comment} | {provenance}" if comment else provenance
        attributes.append({
            "type": ioc_type,
            "value": value,
            "category": "Network activity" if ioc_type in {
                "ip-dst", "ip-src", "domain", "hostname", "url"
            } else "Payload delivery",
            # Detection export is opt-in; unverified indicators are not enabled by default.
            "to_ids": to_ids,
            "comment": combined_comment,
        })

    return {
        "Event": {
            "info": f"CTI: {event_name.strip()} - {threat_actor.strip()}",
            "distribution": "0",
            "threat_level_id": "4",
            "analysis": "0",
            "published": False,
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
    parsed_base = urlsplit(base_url)
    local_hosts = {"localhost", "127.0.0.1", "::1"}
    if parsed_base.scheme != "https" and not (
        parsed_base.scheme == "http" and parsed_base.hostname in local_hosts
    ):
        raise ValueError("MISP_URL must use HTTPS (HTTP is allowed only for loopback hosts).")
    if not parsed_base.hostname or parsed_base.username or parsed_base.password:
        raise ValueError("MISP_URL must be an absolute URL without embedded credentials.")
    if not verify_tls and parsed_base.hostname not in local_hosts:
        raise ValueError("TLS verification may be disabled only for loopback testing.")
    if not key:
        raise RuntimeError("Set MISP_API_KEY in the environment.")

    with Path(ioc_file).open(encoding="utf-8") as stream:
        intel_data = json.load(stream)
    payload = build_misp_event(intel_data)

    response = requests.post(
        f"{base_url}/events/add",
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

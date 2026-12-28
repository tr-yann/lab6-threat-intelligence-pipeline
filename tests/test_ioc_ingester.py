import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))

from ioc_ingester import build_misp_event


def test_builds_private_misp_event_with_validated_iocs():
    payload = build_misp_event({
        "event_name": "Test incident",
        "threat_actor": "Example actor",
        "iocs": [{"type": "domain", "value": "example.test", "comment": "sample"}],
    })
    event = payload["Event"]
    assert event["distribution"] == "0"
    assert event["Attribute"][0]["to_ids"] is False
    assert event["threat_level_id"] == "4"
    assert event["analysis"] == "0"
    assert event["published"] is False
    assert event["Attribute"][0]["value"] == "example.test"


def test_rejects_unsupported_ioc_type():
    with pytest.raises(ValueError, match="Unsupported IOC type"):
        build_misp_event({
            "event_name": "Test",
            "threat_actor": "Actor",
            "iocs": [{"type": "unknown", "value": "x"}],
        })


def test_rejects_empty_ioc_collection():
    with pytest.raises(ValueError, match="non-empty list"):
        build_misp_event({"event_name": "Test", "threat_actor": "Actor", "iocs": []})


@pytest.mark.parametrize(
    ("ioc_type", "value"),
    [
        ("ip-dst", "999.1.1.1"),
        ("md5", "not-a-hash"),
        ("sha256", "abcd"),
        ("domain", "."),
        ("hostname", "bad..example"),
        ("url", "javascript:alert(1)"),
    ],
)
def test_rejects_malformed_ioc_values(ioc_type, value):
    with pytest.raises(ValueError, match="Invalid"):
        build_misp_event({
            "event_name": "Test",
            "threat_actor": "Actor",
            "iocs": [{"type": ioc_type, "value": value}],
        })


def test_create_misp_event_posts_private_event_with_tls_verification(tmp_path, monkeypatch):
    import json
    import ioc_ingester

    ioc_file = tmp_path / "iocs.json"
    ioc_file.write_text(json.dumps({
        "event_name": "Local test",
        "threat_actor": "Training actor",
        "iocs": [{"type": "domain", "value": "example.test"}],
    }), encoding="utf-8")
    captured = {}

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"Event": {"id": 123}}

    def fake_post(url, **kwargs):
        captured.update(url=url, **kwargs)
        return FakeResponse()

    monkeypatch.setattr(ioc_ingester.requests, "post", fake_post)
    event_id = ioc_ingester.create_misp_event(
        ioc_file,
        misp_url="https://misp.example.test",
        api_key="test-api-key",
    )

    assert event_id == "123"
    assert captured["url"] == "https://misp.example.test/events/add"
    assert captured["verify"] is True
    assert captured["timeout"] == ioc_ingester.REQUEST_TIMEOUT
    assert captured["json"]["Event"]["distribution"] == "0"


@pytest.mark.parametrize("base_url", [
    "http://misp.example.test",
    "https://user:password@misp.example.test",
])
def test_rejects_non_loopback_http_and_embedded_misp_credentials(tmp_path, base_url):
    import json
    from ioc_ingester import create_misp_event

    ioc_file = tmp_path / "iocs.json"
    ioc_file.write_text(json.dumps({
        "event_name": "Local test",
        "threat_actor": "Training actor",
        "iocs": [{"type": "domain", "value": "example.test"}],
    }), encoding="utf-8")

    with pytest.raises(ValueError):
        create_misp_event(ioc_file, misp_url=base_url, api_key="test-key")


def test_rejects_misp_response_without_event_id(tmp_path, monkeypatch):
    import json
    import ioc_ingester

    ioc_file = tmp_path / "iocs.json"
    ioc_file.write_text(json.dumps({
        "event_name": "Local test",
        "threat_actor": "Training actor",
        "iocs": [{"type": "domain", "value": "example.test"}],
    }), encoding="utf-8")

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"Event": {}}

    monkeypatch.setattr(ioc_ingester.requests, "post", lambda *args, **kwargs: FakeResponse())
    with pytest.raises(RuntimeError, match="Event.id"):
        ioc_ingester.create_misp_event(
            ioc_file,
            misp_url="http://localhost:8081",
            api_key="test-key",
        )


def test_detection_export_requires_confidence_provenance_and_analyst_review():
    payload = build_misp_event({
        "event_name": "Reviewed incident",
        "threat_actor": "Unattributed",
        "iocs": [{
            "type": "domain", "value": "example.test", "to_ids": True,
            "confidence": 85, "source_reference": "case://CTI-2026-001",
            "analyst_reviewed": True,
        }],
    })
    attribute = payload["Event"]["Attribute"][0]
    assert attribute["to_ids"] is True
    assert "confidence=85/100" in attribute["comment"]
    assert "analyst_reviewed=true" in attribute["comment"]


@pytest.mark.parametrize("ioc", [
    {"type": "domain", "value": "example.test", "to_ids": True, "confidence": 69,
     "source_reference": "case://CTI-1", "analyst_reviewed": True},
    {"type": "domain", "value": "example.test", "to_ids": True, "confidence": 90,
     "analyst_reviewed": True},
    {"type": "domain", "value": "example.test", "to_ids": True, "confidence": 90,
     "source_reference": "case://CTI-1"},
])
def test_detection_export_fails_closed_without_quality_gates(ioc):
    with pytest.raises(ValueError, match="cannot be enabled for detection"):
        build_misp_event({"event_name": "Test", "threat_actor": "Actor", "iocs": [ioc]})


@pytest.mark.parametrize("confidence", [-1, 101, True, "90"])
def test_rejects_invalid_confidence_values(confidence):
    with pytest.raises(ValueError, match="confidence"):
        build_misp_event({
            "event_name": "Test", "threat_actor": "Actor",
            "iocs": [{"type": "domain", "value": "example.test", "confidence": confidence}],
        })


def test_rejects_non_boolean_to_ids_value():
    with pytest.raises(ValueError, match="to_ids"):
        build_misp_event({
            "event_name": "Test",
            "threat_actor": "Actor",
            "iocs": [{"type": "domain", "value": "example.test", "to_ids": "true"}],
        })


def test_official_misp_compose_is_version_pinned_and_local_only():
    from pathlib import Path
    import yaml

    root = Path(__file__).resolve().parents[1]
    compose = yaml.safe_load((root / "03-implementation/docker-compose.yml").read_text(encoding="utf-8"))
    env = (root / "03-implementation/.env.example").read_text(encoding="utf-8")
    assert "CORE_RUNNING_TAG=v3.0.0" in env
    assert "MODULES_RUNNING_TAG=v3.1.7" in env
    assert "GUARD_RUNNING_TAG=v1.4.1" in env
    assert "NGINX_HTTP_PORT=127.0.0.1:8081" in env
    assert "NGINX_HTTPS_PORT=127.0.0.1:8443" in env
    assert "ADMIN_PASSWORD=CHANGE_ME" in env
    assert "MYSQL_ROOT_PASSWORD=CHANGE_ME" in env
    assert not compose["services"]["db"].get("ports")
    assert not compose["services"]["redis"].get("ports")

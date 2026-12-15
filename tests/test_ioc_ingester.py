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
    assert event["Attribute"][0]["to_ids"] is True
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

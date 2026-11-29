"""Bounded API metadata must not silently truncate acquired choices."""

import json
from datetime import UTC, datetime
from types import SimpleNamespace

from limes.public_offices.service import read_offices


def test_choice_metadata_has_an_explicit_global_bound(monkeypatch):
    index = [{"body": f"body/{i}", "institution": f"Body {i}", "term": "2025",
              "role": "member", "key": f"m/{i}", "current": True} for i in range(3)]

    def read(query, params, timeout):
        if "AS roster_index" in query:
            return [{"roster_index": json.dumps(index), "term": None}]
        return []

    monkeypatch.setattr("limes.public_offices.service.MAX_METADATA_ROWS", 2, raising=False)
    result = read_offices(SimpleNamespace(read=read), scope="nw", as_of=datetime.now(UTC))
    assert len(result.choices) == 2
    assert result.metadata_truncated
    assert any("metadata" in message.lower() for message in result.diagnosis)
    assert result.coverage_status == "partial"

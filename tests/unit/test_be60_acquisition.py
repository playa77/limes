"""BE-60 acquisition tests: bounded transport, archiving, recheck, and multi-format support."""

import json
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest

from limes.archive.store import ArchiveStore
from limes.errors import SourceFetchError
from limes.public_offices.acquisition import Acquisition
from limes.public_offices.catalogue import Scope

NOW = datetime(2026, 11, 28, 12, tzinfo=UTC)


class MockDriver:
    def __init__(self):
        self.cursor = None
        self.failure = None
        self.successful_run = None
        self.active_run = "run-1"

    def read(self, *args):
        return [
            {
                "cursor": self.cursor,
                "successful_run": self.successful_run,
                "active_run": self.active_run,
            }
        ]

    def write_batch(self, statements):
        for _query, params in statements:
            if "cursor" in params:
                self.cursor = params["cursor"]
            if "failure" in params:
                self.failure = params["failure"]
        return SimpleNamespace(properties_set=1)


def test_oparl_acquisition_traverses_collections_rechecks_and_assembles(tmp_path):
    driver = MockDriver()
    archive = ArchiveStore(tmp_path / "archive")
    base = "https://oparl.example/api"

    body = {
        "id": f"{base}/body/1",
        "type": "https://schema.oparl.org/1.1/Body",
        "name": "Stadt Example",
        "organization": f"{base}/orgs",
        "person": f"{base}/people",
        "membership": f"{base}/memberships",
        "legislativeTermList": f"{base}/terms",
    }
    council = {
        "id": f"{base}/org/1",
        "type": "https://schema.oparl.org/1.1/Organization",
        "name": "Rat der Stadt Example",
        "body": f"{base}/body/1",
    }
    person = {
        "id": f"{base}/person/1",
        "type": "https://schema.oparl.org/1.1/Person",
        "name": "Erika Muster",
        "body": f"{base}/body/1",
        "membership": [f"{base}/membership/1"],
    }
    term = {
        "id": f"{base}/term/2025",
        "type": "https://schema.oparl.org/1.1/LegislativeTerm",
        "name": "2025-2030",
        "body": f"{base}/body/1",
        "startDate": "2025-11-01",
        "endDate": "2030-10-31",
    }
    membership = {
        "id": f"{base}/membership/1",
        "type": "https://schema.oparl.org/1.1/Membership",
        "person": f"{base}/person/1",
        "organization": f"{base}/org/1",
        "role": "Mitglied",
        "startDate": "2025-11-01",
    }

    responses = {
        f"{base}/body/1": json.dumps({"data": [body]}).encode(),
        f"{base}/orgs": json.dumps({"data": [council]}).encode(),
        f"{base}/people": json.dumps({"data": [person]}).encode(),
        f"{base}/memberships": json.dumps({"data": [membership]}).encode(),
        f"{base}/terms": json.dumps({"data": [term]}).encode(),
    }

    call_count = 0

    def fetch(url: str) -> bytes:
        nonlocal call_count
        call_count += 1
        return responses[url]

    scope = Scope(
        code="nw:05111000:city",
        name="Stadt Example — Rat",
        url=f"{base}/body/1",
        kind="oparl",
        allowed_hosts=("oparl.example",),
        organization_kinds=((f"{base}/org/1", "council"),),
    )

    acq = Acquisition(driver, archive, fetch)
    snapshot = acq.acquire(scope)

    assert snapshot.consistent
    assert snapshot.scope == "nw:05111000:city"
    assert len(snapshot.members) == 1
    member = snapshot.members[0]
    assert member.name == "Erika Muster"
    assert member.role == "Mitglied"
    assert member.term == "2025-2030"
    assert member.service_start == datetime(2025, 11, 1, tzinfo=UTC)
    # Proves 2 full passes (first + consistency check)
    assert call_count == 10
    assert snapshot.expected_ids == [f"{base}/membership/1"]
    assert driver.failure is None


def test_council_acquisition_parses_sessionnet_and_term_urls(tmp_path):
    driver = MockDriver()
    archive = ArchiveStore(tmp_path / "archive")
    base = "https://sessionnet.example"

    html_2025 = b"""<html>
    <meta charset="utf-8">
    <table class="smc-table">
    <tr>
    <td class="pename"><a href="pe0051.asp?__kpenr=101">Muster, Max</a></td>
    <td data-label="Fraktion">SPD</td>
    <td data-label="Mitarbeit">Mitglied</td>
    <td data-label="Beginn">01.11.2025</td>
    <td data-label="Ende"></td>
    </tr>
    </table>
    </html>"""

    html_2020 = b"""<html>
    <meta charset="utf-8">
    <table class="smc-table">
    <tr>
    <td class="pename"><a href="pe0051.asp?__kpenr=102">Alt, Anna</a></td>
    <td data-label="Fraktion">CDU</td>
    <td data-label="Mitarbeit">Mitglied</td>
    <td data-label="Beginn">01.11.2020</td>
    <td data-label="Ende">31.10.2025</td>
    </tr>
    </table>
    </html>"""

    responses = {
        f"{base}/bi/kp0040.asp?__cwpnr=2": html_2025,
        f"{base}/bi/kp0040.asp?__cwpnr=1": html_2020,
    }

    def fetch(url: str) -> bytes:
        return responses[url]

    scope = Scope(
        code="nw:05112000:city",
        name="Stadt Duisburg — Rat",
        url=f"{base}/bi/kp0040.asp?__cwpnr=2",
        kind="sessionnet",
        allowed_hosts=("sessionnet.example",),
        term="2025-2030",
        term_urls=(("2020-2025", f"{base}/bi/kp0040.asp?__cwpnr=1"),),
    )

    acq = Acquisition(driver, archive, fetch)
    snapshot = acq.acquire(scope)

    assert snapshot.consistent
    assert snapshot.scope == "nw:05112000:city"
    assert len(snapshot.members) == 1
    assert snapshot.members[0].name == "Muster, Max"
    assert snapshot.members[0].group == "SPD"
    assert len(snapshot.historical_members) == 1
    assert snapshot.historical_members[0].name == "Alt, Anna"
    assert snapshot.historical_members[0].group == "CDU"
    assert snapshot.historical_members[0].term == "2020-2025"


def test_regional_acquisition_follows_allowed_profiles(tmp_path):
    driver = MockDriver()
    archive = ArchiveStore(tmp_path / "archive")
    base = "https://www.land.nrw"

    directory_html = b"""<main>
    <article class="content-teaser">
        <a href="https://www.land.nrw/ministerpraesident/hendrik-wuest">Hendrik Wuest</a>
    </article>
    </main>"""

    profile_html = b"""<main>
    <h1>Hendrik W\xc3\xbcst</h1>
    <div class="text-image-header-event__subline">
        <h2>Ministerpr\xc3\xa4sident des Landes Nordrhein-Westfalen</h2>
    </div>
    <div class="text-image-header-event__intro">
        <p>Seit dem 27. Oktober 2021 ist Hendrik W\xc3\xbcst Ministerpr\xc3\xa4sident.</p>
    </div>
    </main>"""

    responses = {
        f"{base}/landeskabinett": directory_html,
        f"{base}/ministerpraesident/hendrik-wuest": profile_html,
    }

    def fetch(url: str) -> bytes:
        return responses[url]

    scope = Scope(
        code="nw:05:landesregierung",
        name="Landesregierung Nordrhein-Westfalen",
        url=f"{base}/landeskabinett",
        kind="regional",
        parser_type="govt-directory",
        item_parser_type="govt-profile",
        allowed_hosts=("www.land.nrw",),
    )

    acq = Acquisition(driver, archive, fetch)
    snapshot = acq.acquire(scope)

    assert snapshot.consistent
    assert snapshot.scope == "nw:05:landesregierung"
    assert len(snapshot.members) == 1
    assert snapshot.members[0].name == "Hendrik Wüst"
    assert "Ministerpräsident" in snapshot.members[0].role
    assert snapshot.members[0].service_start == datetime(2021, 10, 27, tzinfo=UTC)


def test_acquisition_fails_on_unqualified_url(tmp_path):
    driver = MockDriver()
    archive = ArchiveStore(tmp_path / "archive")
    scope = Scope(
        code="nw:05:landesregierung",
        name="Landesregierung",
        url="https://www.land.nrw/kabinett",
        allowed_hosts=("www.land.nrw",),
    )
    acq = Acquisition(driver, archive, lambda url: b"")
    with pytest.raises(SourceFetchError, match="unqualified acquisition URL"):
        acq._allow(scope, "https://evil.example/attack")
    with pytest.raises(SourceFetchError, match="unqualified acquisition URL"):
        acq._allow(scope, "http://www.land.nrw/kabinett")  # non-https scheme


def test_acquisition_fails_when_snapshot_changes_during_recheck(tmp_path):
    driver = MockDriver()
    archive = ArchiveStore(tmp_path / "archive")
    calls = 0

    page_a = (
        b"<main><h2>Beh\xc3\xb6rdenleitung</h2><h3>Example Person</h3><p>seit 2022</p></main>"
    )
    page_b = (
        b"<main><h2>Beh\xc3\xb6rdenleitung</h2><h3>Another Person</h3><p>seit 2025</p></main>"
    )

    def fetch(url: str) -> bytes:
        nonlocal calls
        calls += 1
        if calls <= 1:
            return page_a
        return page_b

    scope = Scope(
        code="nw:051:bezirksregierung",
        name="Bezirksregierung D\xc3\xbcsseldorf",
        url="https://www.brd.nrw.de/Ueber-uns/Behoerdenleitung",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.brd.nrw.de",),
    )

    acq = Acquisition(driver, archive, fetch)
    with pytest.raises(SourceFetchError, match="roster changed during acquisition; resubmit"):
        acq.acquire(scope)
    assert driver.failure is not None
    assert "roster changed" in driver.failure


def test_acquisition_fails_on_page_byte_bound(tmp_path, monkeypatch):
    driver = MockDriver()
    archive = ArchiveStore(tmp_path / "archive")
    monkeypatch.setattr("limes.public_offices.acquisition.MAX_PAGE_BYTES", 50)

    scope = Scope(
        code="nw:051:bezirksregierung",
        name="Bezirksregierung Düsseldorf",
        url="https://www.brd.nrw.de/Ueber-uns/Behoerdenleitung",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.brd.nrw.de",),
    )

    acq = Acquisition(driver, archive, lambda url: b"x" * 100)
    with pytest.raises(SourceFetchError, match="byte bound exceeded"):
        acq.acquire(scope)

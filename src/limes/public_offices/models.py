"""Wire and acquisition contracts; dates describe service only when explicitly supplied."""

from __future__ import annotations

from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

# Legacy BE-60 archives encoded identity uncertainty as a conflict. It is
# resolved through the separately audited identity channel, never by dropping
# arbitrary source contradictions or treating an observation ID as persistent.
_IDENTITY_WARNINGS = frozenset({
    "persistent_person_identity_unverified",
    "Official roster row has no persistent person identifier; identity review required.",
})


def claim_conflicts(conflicts: list[str], identity_basis: str | None) -> list[str]:
    if identity_basis == "source_observation":
        return [message for message in conflicts if message not in _IDENTITY_WARNINGS]
    return conflicts


class Member(BaseModel):
    model_config = ConfigDict(extra="forbid")
    external_id: str = Field(min_length=1, max_length=2048)
    membership_kind: Literal["office", "group"] = "office"
    # Provider membership IDs distinguish offices/episodes without splitting a person.
    membership_id: str | None = Field(default=None, min_length=1, max_length=2048)
    body_id: str | None = Field(default=None, min_length=1, max_length=2048)
    body_name: str | None = Field(default=None, min_length=1, max_length=256)
    group_body_id: str | None = Field(default=None, min_length=1, max_length=2048)
    group_body_name: str | None = Field(default=None, min_length=1, max_length=256)
    identity_basis: Literal["source_identifier", "source_observation"] = "source_identifier"
    name: str = Field(min_length=1, max_length=256)
    aliases: list[str] = []
    profile_url: str
    role: str = "member"
    land: str | None = None
    term: str | None = None
    group: str | None = None
    party: str | None = None
    constituency: str | None = None
    mandate_kind: str | None = None
    service_start: datetime | None = None
    service_end: datetime | None = None
    source_updated_text: str | None = None
    service_precision: str | None = None
    bundestag_id: str | None = None
    locator: str
    evidence_hash: str = ""
    evidence_url: str = ""
    profile_evidence_hash: str | None = None
    profile_member_class: str | None = None
    conflicts: list[str] = []
    leadership: list[str] = []
    service_evidence: list[dict[str, str]] = []

    @model_validator(mode="after")
    def validate_episode(self) -> Self:
        if self.membership_kind == "group" and (not self.group or not self.membership_id):
            raise ValueError("explicit group episode requires group and membership identities")
        if bool(self.group_body_id) != bool(self.group_body_name):
            raise ValueError("group body identity and name must be provided together")
        if self.membership_id is not None:
            if not self.body_id or not self.body_name:
                raise ValueError("membership episode requires its official body identity and name")
            dates = (self.service_start, self.service_end)
            if any(value is not None and value.tzinfo is None for value in dates):
                raise ValueError("membership service dates require a timezone")
            if (self.service_start is not None and self.service_end is not None
                    and self.service_end <= self.service_start):
                raise ValueError("membership service interval must be nonempty")
        return self


class Page(BaseModel):
    members: list[Member] = []
    next_urls: list[str] = []
    expected_count: int | None = None
    term: str | None = None
    # Listing without an independent set/count remains visibly unverified.
    check_basis: str = "official_directory_set"
    departed_ids: list[str] = []
    entry_dates: dict[str, datetime] = {}
    source_update_note: str | None = None
    historical_members: list[Member] = []
    name_aliases: dict[str, list[str]] = {}


class Snapshot(BaseModel):
    scope: str
    observed_at: datetime
    members: list[Member]
    expected_ids: list[str]
    pages: list[dict[str, str]]
    term: str | None = None
    expected_count: int | None = None
    check_basis: str = "official_directory_set"
    consistent: bool = False
    source_updates: list[str] = []
    historical_members: list[Member] = []


class ScopeCoverage(BaseModel):
    scope: str
    institution: str
    snapshot_id: str | None = None
    status: Literal["missing", "failed", "partial", "reconciled", "unverified"] = "missing"
    observed_at: datetime | None = None
    term: str | None = None
    expected: int | None = None
    acquired: int = 0
    loaded: int = 0
    distinct_persons: int = 0
    unresolved: int = 0
    failed_rows: int | None = None
    stale: bool | None = None
    check_basis: str | None = None
    diagnosis: list[str] = []


class RosterChoice(BaseModel):
    membership_kind: Literal["office", "group"] = "office"
    scope: str
    body: str | None = None
    institution: str | None = None
    term: str | None = None
    role: str | None = None


class BodyCoverage(ScopeCoverage):
    membership_kind: Literal["office", "group"] = "office"
    body: str
    role: str | None = None


class OfficesResponse(BaseModel):
    coverage_status: Literal["partial", "reconciled"] = "partial"
    scopes: list[ScopeCoverage] = []
    choices: list[RosterChoice] = []
    bodies: list[BodyCoverage] = []
    metadata_truncated: bool = False
    members: list[dict[str, object]] = []
    truncated: bool = False
    diagnosis: list[str] = []


class IdentityReview(BaseModel):
    """An operator's explicit, evidence-backed canonical identity decision."""

    model_config = ConfigDict(extra="forbid")
    request_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    external_id: str = Field(min_length=1, max_length=2048)
    person_id: str = Field(min_length=1, max_length=2048)
    evidence_hash: str = Field(pattern=r"^[a-f0-9]{64}$")
    note: str = Field(min_length=1, max_length=2000)

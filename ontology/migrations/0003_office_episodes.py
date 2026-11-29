"""BE-60 additive optional roster properties (D-113); preserve all existing data."""

from limes.graph.driver import GraphDriver

TO_VERSION = "1.5.0"


def upgrade(driver: GraphDriver) -> None:
    """Optional properties need no rewrite; provision owns the version stamp."""
    return None


def rollback(driver: GraphDriver) -> None:
    """Retain acquired evidence; use a pre-migration backup for older binaries."""
    return None

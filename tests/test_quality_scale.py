"""Barème de qualité de Home Assistant, norme SDR (modèle commun de ha-sdr/quality_scale).

Copier en tests/test_quality_scale.py, remplacer outdoor_brief, et copier
quality_scale/iqs_check.py de ha-sdr dans tools/ sans le modifier.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "outdoor_brief"

# Empreinte publiée dans ha-sdr (CHANGELOG_quality_scale.md) pour la version copiée.
IQS_CHECK_VERSION = "1.1.0"
IQS_CHECK_SHA256 = "f4039d561eb45567d8b57dc568438434aa3bf8f680ea65c1f4b83b4cdf904376"

sys.path.insert(0, str(ROOT / "tools"))
import iqs_check  # noqa: E402


def test_iqs_check_copied_unchanged() -> None:
    path = ROOT / "tools" / "iqs_check.py"
    assert iqs_check.IQS_CHECK_VERSION == IQS_CHECK_VERSION
    assert hashlib.sha256(path.read_bytes()).hexdigest() == IQS_CHECK_SHA256


def test_quality_scale_silver() -> None:
    """Aucun todo en bronze ni en argent, format du cœur, contrôles SDR."""
    errors = iqs_check.run(ROOT / "custom_components" / DOMAIN, tier="silver")
    assert errors == [], "\n".join(errors)

"""Checks on the Electron build configuration in gui/package.json."""

import json
from pathlib import Path

PACKAGE_JSON = Path(__file__).resolve().parent.parent / "gui" / "package.json"


def test_mac_build_opts_into_ad_hoc_signing():
    # electron-builder 26.18 no longer falls back to ad-hoc signing when no
    # Developer ID certificate is found; without this the arm64 app ships
    # with a broken signature and the x64 app unsigned.
    config = json.loads(PACKAGE_JSON.read_text())
    assert config["build"]["mac"].get("identity") == "-"

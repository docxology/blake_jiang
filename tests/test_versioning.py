"""Check the working version separately from historical publication records."""

import datetime
import json
import re
import tomllib
from pathlib import Path

import yaml

from projects.blake_jiang.src.viz import __version__


ROOT = Path(__file__).resolve().parents[1]


def test_working_version_agrees_across_metadata() -> None:
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    assert re.fullmatch(r"[0-9]{4}\.[0-9]{2}\.[0-9]{2}(?:\.[1-9][0-9]*)?", version)
    datetime.date.fromisoformat(version[:10].replace(".", "-"))
    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    (package,) = (item for item in lock["package"] if item["name"] == "blake-jiang")
    assert package["version"] == ".".join(str(int(part)) for part in version.split("."))

    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    metadata = json.loads((ROOT / "codemeta.json").read_text())
    config = yaml.safe_load((ROOT / "docs/manuscript/config.yaml").read_text())
    assert version == __version__ == citation["version"] == metadata["version"]
    assert version == config["paper"]["version"]

    changelog = (ROOT / "CHANGELOG.md").read_text()
    heading = next(
        line for line in changelog.splitlines()
        if line.startswith("## [") and line != "## [Unreleased]"
    )
    assert changelog.count(f"## [{version}]") == 1
    if heading == f"## [{version}] (planned)":
        assert "date-released" not in citation and "datePublished" not in metadata
        assert config["publication"]["release_status"] == "unreleased"
        assert not config["publication"].get("doi")
        assert "May 12, 2026" in config["paper"]["date"]
    else:
        assert heading.startswith(f"## [{version}] - ")
        date = datetime.date.fromisoformat(heading.removeprefix(f"## [{version}] - "))
        assert str(citation["date-released"]) == metadata["datePublished"] == date.isoformat()


def test_historical_citations_stay_distinct() -> None:
    essay = "10.5281/zenodo.20144984"
    assert essay in (ROOT / "README.md").read_text()
    assert essay in (ROOT / "docs/guides/versioning-and-releases.md").read_text()
    assert (ROOT / "blake_jiang_DAF_v1_05-12-2026.pdf").is_file()
    assert "## [1.0.0] - 2026-12-25" in (ROOT / "CHANGELOG.md").read_text()
    assert "Release date: 2026-12-25." in (ROOT / "docs/releases/v1.0.0.md").read_text()

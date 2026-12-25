"""Checks that the profile renders and publishes nothing it should not."""

import re
import runpy
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
FIGURES = sorted((ROOT / "assets").glob("*.svg"))
TEXT_FILES = [
    path
    for path in ROOT.rglob("*")
    if path.suffix in {".md", ".py", ".svg", ".toml", ".yml"}
    and ".git" not in path.parts
]


def test_local_references_exist() -> None:
    """Every image the README points at is in the repository."""
    references = re.findall(r'(?:src|srcset)="([^"]+)"', README)
    assert references
    assert not [ref for ref in references if not (ROOT / ref).is_file()]


def test_images_have_alternative_text() -> None:
    """Every image is described."""
    images = re.findall(r"<img[^>]*>", README)
    assert images
    assert all(re.search(r'alt="[^"]{20,}"', image) for image in images)


@pytest.mark.parametrize("path", FIGURES, ids=lambda path: path.stem)
def test_figure_is_self_contained_svg(path: Path) -> None:
    """Figures parse, carry no live text or script, and load nothing external."""
    source = path.read_text(encoding="utf-8")
    ET.fromstring(source)
    assert "<script" not in source and "<text" not in source
    assert "href=" not in source
    assert path.stat().st_size < 100_000


@pytest.mark.parametrize("script", ["build_header", "build_jepa"])
def test_figures_match_their_generator(script: str, tmp_path: Path) -> None:
    """Committed figures are what the generators produce."""
    generator = runpy.run_path(str(ROOT / "scripts" / f"{script}.py"))
    generator["main"].__globals__["ASSETS"] = tmp_path
    generator["main"]()
    built = sorted(tmp_path.iterdir())
    assert len(built) == 4
    for path in built:
        assert (ROOT / "assets" / path.name).read_text() == path.read_text(), path.name


@pytest.mark.parametrize("path", TEXT_FILES, ids=lambda path: path.name)
def test_no_contact_details_or_local_paths(path: Path) -> None:
    """No e-mail address or home-directory path is published."""
    source = path.read_text(encoding="utf-8")
    assert not re.search(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", source)
    assert not re.search(r"/(?:Users|home)/\w+/", source)

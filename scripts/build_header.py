"""Build the profile header: one research loop, edited by a person and an agent.

Text is converted to outlines so the SVGs render identically on every system.
Run from the repository root: ``python scripts/build_header.py``.
"""

from pathlib import Path
from typing import NamedTuple

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
ASSETS = ROOT / "assets"

TITLE = "SorbetUP"
STEPS = ("hypothesis", "implement", "experiment", "analyse", "refine")
DESCRIPTION = (
    "SorbetUP. Learning representations, and building tools that people and "
    "agents share. A research loop: hypothesis, implement, experiment, analyse, "
    "refine, then back to hypothesis."
)


class Theme(NamedTuple):
    """Colours for one GitHub colour scheme."""

    ink: str
    muted: str
    line: str
    node: str
    me: str
    agent: str
    on_accent: str


THEMES = {
    "light": Theme(
        "#1f2328", "#59636e", "#afb8c1", "#f6f8fa", "#4f46e5", "#0f766e", "#ffffff"
    ),
    "dark": Theme(
        "#e6edf3", "#9198a1", "#3d444d", "#151b23", "#a5b4fc", "#5eead4", "#0d1117"
    ),
}


class Face:
    """A font that can draw a string as a single SVG path."""

    def __init__(self, name: str) -> None:
        font = TTFont(FONTS / f"{name}.woff2")
        self.units: int = font["head"].unitsPerEm
        self.cmap: dict[int, str] = font.getBestCmap()
        self.glyphs = font.getGlyphSet()

    def width(self, text: str, size: float) -> float:
        """Return the advance width of ``text`` at ``size``."""
        advance = sum(self.glyphs[self.cmap[ord(c)]].width for c in text)
        return advance * size / self.units

    def draw(
        self,
        text: str,
        x: float,
        y: float,
        size: float,
        fill: str,
        center: bool = False,
    ) -> str:
        """Return ``text`` as outlines with its baseline at ``y``."""
        if center:
            x -= self.width(text, size) / 2
        scale = size / self.units
        parts = []
        for char in text:
            glyph = self.glyphs[self.cmap[ord(char)]]
            pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:g}")
            glyph.draw(pen)
            if pen.getCommands():
                parts.append(
                    f'<path transform="translate({x:.2f} {y:.2f}) '
                    f'scale({scale:.5f} {-scale:.5f})" d="{pen.getCommands()}"/>'
                )
            x += glyph.width * scale
        return f'<g fill="{fill}">{"".join(parts)}</g>'


def node(x: float, y: float, w: float, h: float, theme: Theme) -> str:
    """Return one block of the graph."""
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" '
        f'fill="{theme.node}" stroke="{theme.line}"/>'
    )


def port(x: float, y: float, theme: Theme) -> str:
    """Return a connection port."""
    return f'<circle cx="{x}" cy="{y}" r="3.5" fill="{theme.me}"/>'


def cursor(x: float, y: float, label: str, color: str, mono: Face, theme: Theme) -> str:
    """Return a named collaborator cursor with its tip at (x, y)."""
    width = mono.width(label, 13) + 18
    return (
        f'<path d="M{x} {y}l0 20l5.5-4.5l4.5 9l5-2.5l-4.5-8.5l7.5-.5z" '
        f'fill="{color}"/>'
        f'<rect x="{x + 16}" y="{y + 10}" width="{width:.1f}" height="21" rx="10.5" '
        f'fill="{color}"/>' + mono.draw(label, x + 25, y + 25, 13, theme.on_accent)
    )


def pulse(path: str, theme: Theme) -> str:
    """Return the loop's return edge and the signal travelling along the graph."""
    return (
        f'<path d="{path}" fill="none" stroke="{theme.me}" stroke-width="1.4" '
        'stroke-dasharray="4 6"/>'
    )


def signal(route: str, theme: Theme) -> str:
    """Return a dot that circulates through the loop."""
    return (
        # Invisible until animated, so static renderers do not show a stray dot.
        f'<circle class="signal" r="4.5" fill="{theme.agent}" opacity="0">'
        '<set attributeName="opacity" to="1" begin="0s"/>'
        f'<animateMotion dur="14s" repeatCount="indefinite" path="{route}"/></circle>'
    )


def document(width: int, height: int, body: str) -> str:
    """Wrap ``body`` in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{DESCRIPTION}">'
        f"<title>{DESCRIPTION}</title>"
        "<style>@media (prefers-reduced-motion: reduce){.signal{display:none}}</style>"
        f"{body}</svg>\n"
    )


def wide(theme: Theme, sans: Face, bold: Face, mono: Face) -> str:
    """Return the desktop header."""
    body = bold.draw(TITLE, 4, 56, 52, theme.ink)
    body += sans.draw(
        "Learning representations. Building tools", 4, 96, 20, theme.muted
    )
    body += sans.draw("that people and agents share.", 4, 123, 20, theme.muted)

    box_w, box_h, gap, top = 140, 54, 38, 186
    middle = top + box_h / 2
    for index, step in enumerate(STEPS):
        x = 14 + index * (box_w + gap)
        body += node(x, top, box_w, box_h, theme)
        body += mono.draw(step, x + box_w / 2, middle + 5, 15, theme.ink, center=True)
        if index < len(STEPS) - 1:
            body += (
                f'<path d="M{x + box_w} {middle}h{gap}" stroke="{theme.me}" '
                'stroke-width="1.6"/>'
            )
        body += port(x, middle, theme) + port(x + box_w, middle, theme)

    back = (
        f"M866 {middle}C892 {middle} 884 276 812 276H68C-4 276 -12 {middle} 14 {middle}"
    )
    route = f"M14 {middle}H866{back[back.index('C'):]}"
    body += pulse(back, theme)
    body += cursor(318, 160, "me", theme.me, mono, theme)
    body += cursor(668, 166, "agent", theme.agent, mono, theme)
    # The signal is painted first so that it passes behind the blocks.
    return document(880, 284, signal(route, theme) + body)


def narrow(theme: Theme, sans: Face, bold: Face, mono: Face) -> str:
    """Return the phone header, with the loop stacked vertically."""
    body = bold.draw(TITLE, 4, 52, 48, theme.ink)
    for index, line in enumerate(
        ("Learning representations.", "Building tools that people", "and agents share.")
    ):
        body += sans.draw(line, 4, 90 + index * 27, 21, theme.muted)

    box_w, box_h, gap, left, top = 220, 46, 22, 70, 178
    center = left + box_w / 2
    for index, step in enumerate(STEPS):
        y = top + index * (box_h + gap)
        body += node(left, y, box_w, box_h, theme)
        body += mono.draw(step, center, y + 29, 17, theme.ink, center=True)
        if index < len(STEPS) - 1:
            body += (
                f'<path d="M{center} {y + box_h}v{gap}" stroke="{theme.me}" '
                'stroke-width="1.6"/>'
            )
            body += port(center, y + box_h, theme)
        if index:
            body += port(center, y, theme)

    first = top + box_h / 2
    last = top + (len(STEPS) - 1) * (box_h + gap) + box_h / 2
    back = f"M{left} {last}C12 {last} 12 {first} {left} {first}"
    route = f"M{left} {first}H{center}V{last}H{left}" + back[back.index("C") :]
    body += pulse(back, theme)
    body += port(left, first, theme) + port(left, last, theme)
    body += cursor(268, 230, "me", theme.me, mono, theme)
    body += cursor(252, 408, "agent", theme.agent, mono, theme)
    # The signal is painted first so that it passes behind the blocks.
    return document(360, 510, signal(route, theme) + body)


def main() -> None:
    """Write the four header variants."""
    faces = (Face("plex-sans-400"), Face("plex-sans-600"), Face("plex-mono-400"))
    for name, theme in THEMES.items():
        for layout in (wide, narrow):
            target = ASSETS / f"header-{layout.__name__}-{name}.svg"
            target.write_text(layout(theme, *faces), encoding="utf-8")


if __name__ == "__main__":
    main()

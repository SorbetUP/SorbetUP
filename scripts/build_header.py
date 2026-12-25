"""Build the profile header: an action-conditioned joint-embedding predictor.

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

DESCRIPTION = (
    "Diagram of a joint-embedding predictive architecture. An encoder maps the "
    "observation x at time t to z. A predictor, given an action, estimates the next "
    "representation, which is compared with the output of a target encoder, a moving "
    "average of the first, applied to the next observation."
)


class Theme(NamedTuple):
    """Colours for one GitHub colour scheme."""

    ink: str
    muted: str
    line: str
    node: str
    context: str
    target: str


THEMES = {
    "light": Theme("#1f2328", "#59636e", "#afb8c1", "#f6f8fa", "#4f46e5", "#0f766e"),
    "dark": Theme("#e6edf3", "#9198a1", "#3d444d", "#151b23", "#a5b4fc", "#5eead4"),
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


class Painter(NamedTuple):
    """Fonts and colours shared by the drawing helpers."""

    sans: Face
    mono: Face
    theme: Theme

    def block(self, x: float, y: float, w: float, label: str, color: str) -> str:
        """Return a network block centred on (x, y)."""
        return (
            f'<rect x="{x - w / 2}" y="{y - 23}" width="{w}" height="46" rx="9" '
            f'fill="{self.theme.node}" stroke="{color}" stroke-width="1.4"/>'
            + self.mono.draw(label, x, y + 5, 15, self.theme.ink, center=True)
        )

    def variable(
        self, x: float, y: float, name: str, index: str, hat: bool = False
    ) -> str:
        """Return a circled variable with a subscript, centred on (x, y)."""
        ink = self.theme.ink
        width = self.sans.width(name, 19) + self.sans.width(index, 12)
        left = x - width / 2
        body = (
            f'<circle cx="{x}" cy="{y}" r="26" fill="none" '
            f'stroke="{self.theme.line}" stroke-width="1.4"/>'
            + self.sans.draw(name, left, y + 5, 19, ink)
            + self.sans.draw(index, left + self.sans.width(name, 19), y + 10, 12, ink)
        )
        if hat:
            middle = left + self.sans.width(name, 19) / 2
            body += (
                f'<path d="M{middle - 4:.1f} {y - 10}l4-4l4 4" fill="none" '
                f'stroke="{ink}" stroke-width="1.4"/>'
            )
        return body

    def label(self, x: float, y: float, text: str, center: bool = True) -> str:
        """Return a small annotation."""
        return self.sans.draw(text, x, y, 13, self.theme.muted, center=center)


def arrow(path: str, tip: tuple[float, float], heading: str, color: str) -> str:
    """Return a connection ending in an arrow head at ``tip``."""
    x, y = tip
    head = {
        "right": f"M{x - 7} {y - 4}L{x} {y}L{x - 7} {y + 4}",
        "down": f"M{x - 4} {y - 7}L{x} {y}L{x + 4} {y - 7}",
        "up": f"M{x - 4} {y + 7}L{x} {y}L{x + 4} {y + 7}",
        "left": f"M{x + 7} {y - 4}L{x} {y}L{x + 7} {y + 4}",
    }[heading]
    return (
        f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.6"/>'
        f'<path d="{head}" fill="none" stroke="{color}" stroke-width="1.6"/>'
    )


def dashed(path: str, color: str) -> str:
    """Return a link that carries no forward signal."""
    return (
        f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.4" '
        'stroke-dasharray="4 6"/>'
    )


def signal(route: str, color: str) -> str:
    """Return a dot travelling along ``route``."""
    return (
        # Invisible until animated, so static renderers do not show a stray dot.
        f'<circle class="signal" r="4.5" fill="{color}" opacity="0">'
        '<set attributeName="opacity" to="1" begin="0s"/>'
        f'<animateMotion dur="6s" repeatCount="indefinite" path="{route}"/></circle>'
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


def wide(paint: Painter) -> str:
    """Return the desktop header: context path above, target path below."""
    theme = paint.theme
    top, bottom = 46, 196
    c, t = theme.context, theme.target

    # Signals are painted first so that they pass behind the blocks.
    body = signal(f"M30 {top}H788", c) + signal(f"M30 {bottom}H788", t)

    body += arrow(f"M56 {top}H105", (105, top), "right", c)
    body += arrow(f"M245 {top}H299", (299, top), "right", c)
    body += arrow(f"M351 {top}H465", (465, top), "right", c)
    body += arrow(f"M615 {top}H762", (762, top), "right", c)
    body += arrow(f"M56 {bottom}H95", (95, bottom), "right", t)
    body += arrow(f"M255 {bottom}H762", (762, bottom), "right", t)
    body += arrow(f"M540 130V{top + 23}", (540, top + 23), "up", theme.muted)

    body += dashed(f"M175 {top + 23}V{bottom - 23}", theme.muted)
    body += paint.label(186, 126, "moving average, no gradient", center=False)
    body += dashed(f"M788 {top + 26}V{bottom - 26}", theme.ink)
    body += paint.label(736, 126, "prediction") + paint.label(736, 143, "error")

    body += paint.variable(30, top, "x", "t") + paint.variable(30, bottom, "x", "t+1")
    body += paint.block(175, top, 140, "encoder", c)
    body += paint.variable(325, top, "z", "t")
    body += paint.block(540, top, 150, "predictor", c)
    body += paint.variable(788, top, "z", "t+1", hat=True)
    body += paint.block(175, bottom, 160, "target encoder", t)
    body += paint.variable(788, bottom, "z", "t+1")
    body += paint.variable(540, 156, "a", "t")
    return document(880, 232, body)


def narrow(paint: Painter) -> str:
    """Return the phone header: the two paths side by side, flowing downwards."""
    theme = paint.theme
    left, right = 88, 272
    c, t = theme.context, theme.target

    body = signal(f"M{left} 30V430", c) + signal(f"M{right} 30V430", t)

    body += arrow(f"M{left} 56V93", (left, 93), "down", c)
    body += arrow(f"M{left} 139V174", (left, 174), "down", c)
    body += arrow(f"M{left} 226V277", (left, 277), "down", c)
    body += arrow(f"M{left} 323V404", (left, 404), "down", c)
    body += arrow(f"M{right} 56V93", (right, 93), "down", t)
    body += arrow(f"M{right} 139V404", (right, 404), "down", t)
    body += arrow(f"M184 300H{left + 70}", (left + 70, 300), "left", theme.muted)

    body += dashed(f"M{left + 70} 116H{right - 75}", theme.muted)
    body += paint.label(180, 154, "moving average,")
    body += paint.label(180, 171, "no gradient")
    body += dashed(f"M{left + 26} 430H{right - 26}", theme.ink)
    body += paint.label(180, 422, "prediction error")

    body += paint.variable(left, 30, "x", "t") + paint.variable(right, 30, "x", "t+1")
    body += paint.block(left, 116, 140, "encoder", c)
    body += paint.block(right, 116, 150, "target encoder", t)
    body += paint.variable(left, 200, "z", "t")
    body += paint.block(left, 300, 140, "predictor", c)
    body += paint.variable(210, 300, "a", "t")
    body += paint.variable(left, 430, "z", "t+1", hat=True)
    body += paint.variable(right, 430, "z", "t+1")
    return document(360, 462, body)


def main() -> None:
    """Write the four header variants."""
    sans, mono = Face("plex-sans-400"), Face("plex-mono-400")
    for name, theme in THEMES.items():
        for layout in (wide, narrow):
            target = ASSETS / f"header-{layout.__name__}-{name}.svg"
            target.write_text(layout(Painter(sans, mono, theme)), encoding="utf-8")


if __name__ == "__main__":
    main()

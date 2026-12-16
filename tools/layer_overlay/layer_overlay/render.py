"""Draws the Sofle and its legends with QPainter (used by every window).

Style: floating hologram glass. There is no panel behind the keyboard; each key
is a dark, see-through glass tile with a soft top sheen, faint scanlines and a
luminous outline tinted by what the key does. The held layer key glows in the
layer colour, and thin corner brackets frame each half like a HUD. Legends sit
on a dark halo so they stay readable on light or busy desktops.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from importlib import resources
from typing import Any

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen

from . import keycodes as kc

# Luminous tints for outlines and legends, by key category.
TINT = {
    kc.NONE: "#94a3b8",
    kc.ALPHA: "#e2e8f0",
    kc.SYMBOL: "#67e8f9",
    kc.DIGIT: "#f8fafc",
    kc.NAV: "#86efac",
    kc.EDIT: "#93c5fd",
    kc.MOD: "#fdba74",
    kc.LAYER: "#fde68a",
    kc.SYSTEM: "#d8b4fe",
    kc.DANGER: "#fca5a5",
}
GLASS_TOP = QColor(30, 41, 59, 140)
GLASS_BOTTOM = QColor(2, 6, 23, 185)
SHADOW = QColor(0, 0, 0, 80)
HALO = QColor(0, 0, 0, 165)
GHOST = QColor(148, 163, 184, 45)
MONO = ["JetBrains Mono", "Cascadia Mono", "Consolas", "DejaVu Sans Mono", "monospace"]


@dataclass
class KeymapData:
    layout: list[dict[str, Any]]
    names: list[str]
    colors: list[str]
    codes: list[list[int]]  # [layer][layout index]
    decoder: kc.Decoder
    live: bool = False  # codes came from the keyboard (VIA) instead of keymap.c

    @classmethod
    def bundled(cls) -> KeymapData:
        text = resources.files("layer_overlay").joinpath("data/layers.json").read_text(encoding="utf-8")
        data = json.loads(text)
        names = [layer["name"] for layer in data["layers"]]
        return cls(
            layout=data["layout"],
            names=names,
            colors=[layer["color"] for layer in data["layers"]],
            codes=[layer["codes"] for layer in data["layers"]],
            decoder=kc.Decoder(layer_names=names),
        )

    @property
    def matrix_size(self) -> tuple[int, int]:
        rows = max(k["matrix"][0] for k in self.layout) + 1
        cols = max(k["matrix"][1] for k in self.layout) + 1
        return rows, cols

    def with_live_keymap(self, matrix_codes: list[list[int]]) -> KeymapData:
        """Use codes read from the keyboard ([layer][row * cols + col])."""
        _, cols = self.matrix_size
        layers = []
        for layer in range(min(len(matrix_codes), len(self.names))):
            layers.append([matrix_codes[layer][k["matrix"][0] * cols + k["matrix"][1]] for k in self.layout])
        return KeymapData(self.layout, self.names, self.colors, layers, self.decoder, live=True)

    def differs_from(self, other: KeymapData) -> bool:
        return self.codes != other.codes[: len(self.codes)]

    def keys(self, layer: int) -> list[kc.Key]:
        return [self.decoder.decode(code) for code in self.codes[layer]]

    def held_positions(self, layer: int) -> set[int]:
        """Keys on lower layers that switch to this layer."""
        held = set()
        for lower in range(layer):
            for pos, code in enumerate(self.codes[lower]):
                if self.decoder.decode(code).layer == layer:
                    held.add(pos)
        return held

    def color(self, layer: int) -> QColor:
        return QColor(self.colors[layer] if layer < len(self.colors) else "#888888")

    def aspect(self) -> float:
        w = max(k["x"] + k.get("w", 1) for k in self.layout)
        h = max(k["y"] + k.get("h", 1) for k in self.layout)
        return w / h


def mono_font(pixels: float, bold: bool = False, spacing: float = 100) -> QFont:
    font = QFont()
    font.setFamilies(MONO)
    font.setStyleHint(QFont.StyleHint.Monospace)
    font.setPixelSize(max(6, int(pixels)))
    font.setBold(bold)
    if spacing != 100:
        font.setLetterSpacing(QFont.SpacingType.PercentageSpacing, spacing)
    return font


def chamfer(r: QRectF, cut: float) -> QPainterPath:
    """Rectangle with its corners cut at 45 degrees."""
    path = QPainterPath()
    path.moveTo(r.left() + cut, r.top())
    path.lineTo(r.right() - cut, r.top())
    path.lineTo(r.right(), r.top() + cut)
    path.lineTo(r.right(), r.bottom() - cut)
    path.lineTo(r.right() - cut, r.bottom())
    path.lineTo(r.left() + cut, r.bottom())
    path.lineTo(r.left(), r.bottom() - cut)
    path.lineTo(r.left(), r.top() + cut)
    path.closeSubpath()
    return path


def with_alpha(color: QColor | str, alpha: int) -> QColor:
    c = QColor(color)
    c.setAlpha(alpha)
    return c


def glow_stroke(p: QPainter, path: QPainterPath, color: QColor, strength: float = 1.0) -> None:
    """Luminous edge: wide faint strokes under a thin bright one."""
    for width, alpha in ((5.5, 20), (2.8, 46), (1.1, 200)):
        pen = QPen(with_alpha(color, min(255, int(alpha * strength))), width)
        pen.setJoinStyle(Qt.PenJoinStyle.MiterJoin)
        p.strokePath(path, pen)


def glow_text(p: QPainter, rect: QRectF, text: str, color: QColor, font: QFont, glow: bool = True) -> None:
    """Text on a dark halo (readable anywhere) with a soft glow in its colour."""
    flags = Qt.AlignmentFlag.AlignCenter
    p.setFont(font)
    p.setPen(HALO)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        p.drawText(rect.translated(dx, dy), flags, text)
    if glow:
        p.setPen(with_alpha(color, 80))
        for dx, dy in ((-0.7, 0), (0.7, 0), (0, -0.7), (0, 0.7)):
            p.drawText(rect.translated(dx, dy), flags, text)
    p.setPen(QColor(color).lighter(115))
    p.drawText(rect, flags, text)


def paint_key(p: QPainter, r: QRectF, unit: float, tint: QColor, held: bool) -> None:
    """One glass key: shadow, body, sheen, scanlines, luminous edge."""
    cut = unit * 0.11
    path = chamfer(r, cut)
    p.fillPath(chamfer(r.adjusted(-1.5, -0.5, 1.5, 2.5), cut), SHADOW)

    body = QLinearGradient(r.topLeft(), r.bottomLeft())
    if held:
        body.setColorAt(0, with_alpha(tint, 215))
        body.setColorAt(1, with_alpha(QColor(tint).darker(170), 200))
    else:
        body.setColorAt(0, GLASS_TOP)
        body.setColorAt(1, GLASS_BOTTOM)
    p.fillPath(path, body)
    if not held:
        p.fillPath(path, with_alpha(tint, 16))  # faint category wash

    p.save()
    p.setClipPath(path)
    sheen_h = r.height() * 0.55
    sheen = QLinearGradient(r.topLeft(), QPointF(r.left(), r.top() + sheen_h))
    sheen.setColorAt(0, QColor(255, 255, 255, 70 if held else 44))
    sheen.setColorAt(1, QColor(255, 255, 255, 0))
    p.fillRect(QRectF(r.left(), r.top(), r.width(), sheen_h), sheen)
    p.setPen(QPen(QColor(255, 255, 255, 10), 1))
    y = r.top() + 2.0
    while y < r.bottom():
        p.drawLine(QPointF(r.left(), y), QPointF(r.right(), y))
        y += 3.0
    p.restore()

    glow_stroke(p, path, tint, 1.35 if held else 1.0)


def paint_brackets(p: QPainter, box: QRectF, color: QColor, length: float) -> None:
    """HUD corner brackets around a half."""
    corners = (
        (box.left(), box.top(), 1, 1),
        (box.right(), box.top(), -1, 1),
        (box.left(), box.bottom(), 1, -1),
        (box.right(), box.bottom(), -1, -1),
    )
    for width, alpha in ((4.0, 40), (1.4, 190)):
        pen = QPen(with_alpha(color, alpha), width)
        pen.setCapStyle(Qt.PenCapStyle.FlatCap)
        p.setPen(pen)
        for x, y, dx, dy in corners:
            p.drawLine(QPointF(x, y), QPointF(x + dx * length, y))
            p.drawLine(QPointF(x, y), QPointF(x, y + dy * length))


def paint_title(p: QPainter, rect: QRectF, text: str, chip: str, accent: QColor) -> None:
    """Layer name, a fading HUD line and an optional status chip."""
    font = mono_font(rect.height() * 0.62, bold=True, spacing=118)
    p.setFont(font)
    width = p.fontMetrics().horizontalAdvance(text) + 6
    glow_text(p, QRectF(rect.left(), rect.top(), width, rect.height()), text, accent, font)
    x0 = rect.left() + width + rect.height() * 0.4
    if chip:
        chip_font = mono_font(rect.height() * 0.38, bold=True, spacing=112)
        p.setFont(chip_font)
        cw = p.fontMetrics().horizontalAdvance(chip) + rect.height() * 0.6
        ch = rect.height() * 0.58
        chip_rect = QRectF(x0, rect.center().y() - ch / 2, cw, ch)
        path = chamfer(chip_rect, ch * 0.25)
        p.fillPath(path, with_alpha(accent, 40))
        glow_stroke(p, path, accent, 0.8)
        glow_text(p, chip_rect, chip, accent, chip_font, glow=False)
        x0 = chip_rect.right() + rect.height() * 0.4
    line = QLinearGradient(QPointF(x0, 0), QPointF(rect.right(), 0))
    line.setColorAt(0, with_alpha(accent, 170))
    line.setColorAt(1, with_alpha(accent, 0))
    p.setPen(QPen(line, 1.2))
    p.drawLine(QPointF(x0, rect.center().y()), QPointF(rect.right(), rect.center().y()))


def paint_layer(
    p: QPainter,
    rect: QRectF,
    data: KeymapData,
    layer: int,
    title: str | None = None,
    locked: bool = False,
    opacity: float = 1.0,
) -> None:
    """Draw one layer floating in rect (no backdrop)."""
    p.save()
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setRenderHint(QPainter.RenderHint.TextAntialiasing)
    p.setOpacity(opacity)

    accent = QColor(data.color(layer)).lighter(125)
    pad = rect.height() * 0.05
    title_h = rect.height() * 0.11
    chip = "LOCKED" if locked else ("LIVE" if data.live else "")
    paint_title(p, QRectF(rect.left() + pad, rect.top() + pad * 0.5, rect.width() - 2 * pad, title_h), title or data.names[layer], chip, accent)

    area = QRectF(rect.left() + pad, rect.top() + pad + title_h * 1.25, rect.width() - 2 * pad, rect.height() - 2 * pad - title_h * 1.25)
    units_w = max(k["x"] + k.get("w", 1) for k in data.layout)
    units_h = max(k["y"] + k.get("h", 1) for k in data.layout)
    unit = min(area.width() / units_w, area.height() / units_h)
    ox = area.left() + (area.width() - unit * units_w) / 2
    oy = area.top() + (area.height() - unit * units_h) / 2

    keys = data.keys(layer)
    held = data.held_positions(layer)
    # Short legends (symbols) big, words smaller so they still fit.
    fonts = {2: mono_font(unit * 0.40, bold=True), 4: mono_font(unit * 0.29, bold=True), 99: mono_font(unit * 0.22, bold=True)}
    sub_font = mono_font(unit * 0.18)
    inset = unit * 0.07
    middle = units_w / 2
    halves: list[QRectF | None] = [None, None]

    for pos, (k, key) in enumerate(zip(data.layout, keys)):
        w, h = k.get("w", 1), k.get("h", 1)
        r = QRectF(ox + k["x"] * unit + inset, oy + k["y"] * unit + inset, w * unit - 2 * inset, h * unit - 2 * inset)
        side = 0 if k["x"] + w / 2 < middle else 1
        halves[side] = r if halves[side] is None else halves[side].united(r)

        is_held = pos in held
        if key.category == kc.NONE and not is_held:
            p.strokePath(chamfer(r, unit * 0.11), QPen(GHOST, 1))  # pass-through key: a faint ghost
            continue
        tint = accent if is_held else QColor(TINT.get(key.category, TINT[kc.ALPHA]))
        paint_key(p, r, unit, tint, is_held)

        legend = data.names[layer] if is_held else key.legend
        sub = "held" if is_held else key.sub
        text_color = QColor("#f8fafc") if is_held else tint
        font = next(f for limit, f in fonts.items() if len(legend) <= limit)
        main = QRectF(r.left(), r.top(), r.width(), r.height() * (0.7 if sub else 1.0))
        glow_text(p, main, legend, text_color, font)
        if sub:
            glow_text(p, QRectF(r.left(), r.top() + r.height() * 0.6, r.width(), r.height() * 0.36), sub, with_alpha(text_color, 190), sub_font, glow=False)

    for box in halves:
        if box is not None:
            paint_brackets(p, box.adjusted(-unit * 0.16, -unit * 0.16, unit * 0.16, unit * 0.16), accent, unit * 0.32)
    p.restore()


def paint_sheet(p: QPainter, rect: QRectF, data: KeymapData, opacity: float = 1.0) -> None:
    """All layers stacked vertically (cheat sheet)."""
    count = len(data.codes)
    gap = 14
    h = (rect.height() - gap * (count - 1)) / count
    for layer in range(count):
        paint_layer(p, QRectF(rect.left(), rect.top() + layer * (h + gap), rect.width(), h), data, layer, opacity=opacity)

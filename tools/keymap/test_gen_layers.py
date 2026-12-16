"""Tests for tools/keymap/gen_layers.py (need a qmk_firmware checkout)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_layers  # noqa: E402


@pytest.fixture(scope="module")
def generated():
    try:
        qmk = gen_layers.find_qmk(os.environ.get("QMK_HOME"))
    except SystemExit:
        pytest.skip("no qmk_firmware checkout")
    return gen_layers.build(qmk)


def test_five_layers_of_sixty_keys(generated):
    layers, _ = generated
    assert [layer["name"] for layer in layers["layers"]] == ["BASE", "NUM", "SYM", "NAV", "FUN"]
    assert len(layers["layout"]) == 60
    for layer in layers["layers"]:
        assert len(layer["codes"]) == 60


def test_every_key_has_a_real_legend(generated):
    layers, keycodes = generated
    decoder = gen_layers.Decoder(keycodes, [layer["name"] for layer in layers["layers"]])
    for layer in layers["layers"]:
        for code in layer["codes"]:
            if code in (0, 1):
                continue
            key = decoder.decode(code)
            assert key.legend and key.legend != f"{code:04X}", (layer["name"], hex(code))


def legends_of(generated, name):
    layers, keycodes = generated
    decoder = gen_layers.Decoder(keycodes)
    layer = next(layer for layer in layers["layers"] if layer["name"] == name)
    return [decoder.decode(c).legend for c in layer["codes"]]


# Layout order per row: 6 left keys (outer -> inner), then 6 right keys
# (inner -> outer). Row 1 is indices 12..23, row 2 is 24..35.


def test_sym_follows_the_finnish_number_row(generated):
    sym = legends_of(generated, "SYM")
    # Key under a digit = Shift + digit (row 1); one lower = AltGr + digit.
    # Left digits 1-5, right digits 6 7 8 9 0 +.
    assert sym[13:18] == ["!", '"', "#", "~", "%"]  # ¤ swapped for ~
    assert sym[18:24] == ["&", "/", "(", ")", "=", "?"]
    assert sym[25:30] == ["'", "@", "*", "$", "="]  # blank/£/€ swapped
    assert sym[30:36] == ["+", "{", "[", "]", "}", "\\"]


def test_nav_has_f_keys_on_the_number_row(generated):
    nav = legends_of(generated, "NAV")
    assert nav[1:6] == ["F1", "F2", "F3", "F4", "F5"]
    assert nav[6:12] == ["F6", "F7", "F8", "F9", "F10", "F11"]
    assert nav[23] == "F12"  # right edge, below F11


def test_committed_data_is_up_to_date(generated):
    layers, keycodes = generated
    data = gen_layers.OVERLAY_DATA
    assert json.loads((data / "layers.json").read_text(encoding="utf-8")) == layers, "run tools/keymap/gen_layers.py"
    assert json.loads((data / "keycodes.json").read_text(encoding="utf-8")) == keycodes, "run tools/keymap/gen_layers.py"

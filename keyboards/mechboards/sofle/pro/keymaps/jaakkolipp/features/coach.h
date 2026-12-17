// Copyright 2026 Jaakko Lipponen
// SPDX-License-Identifier: GPL-2.0-or-later
//
// Coaching hints for switching to the SYM layer (off by default, FUN Coach).
// When a symbol that SYM also has is typed the old way on BASE (Shift or
// AltGr + key), the left OLED shows where it lives, e.g. "(" and "SYM+I".
#pragma once

#include QMK_KEYBOARD_H
#include "shared.h"

// Labels for keys the OLED font has no glyph for (drawn as O/A with marks).
enum coach_label {
    COACH_LABEL_ODIA = 1, // Ö
    COACH_LABEL_ADIA,     // Ä
    COACH_LABEL_ARNG,     // Å
};

// hint_symbol value used for "coach switched on/off" feedback; hint_label is
// then 1 (on) or 0 (off).
#define COACH_TOGGLE_FEEDBACK 0

#ifndef COACH_HINT_MS
#    define COACH_HINT_MS 3000
#endif

bool process_coach(uint16_t keycode, keyrecord_t *record);
// Master: copy the latest hint into the shared state.
void coach_fill(shared_t *s);

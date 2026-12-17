// Copyright 2026 Jaakko Lipponen
// SPDX-License-Identifier: GPL-2.0-or-later

#include "coach.h"
#include "keycodes.h"
#include "keymap_finnish.h"
#include "fi_keys.h"

// Symbols the OLED font can draw, keyed by how they appear on SYM.
static const struct {
    uint16_t code;
    char     ascii;
} symbols[] = {
    {FI_EXLM, '!'}, {FI_DQUO, '"'}, {FI_HASH, '#'}, {FI_PERC, '%'}, {FI_AMPR, '&'}, {FI_SLSH, '/'},
    {FI_LPRN, '('}, {FI_RPRN, ')'}, {FI_EQL, '='},  {FI_QUES, '?'}, {FI_AT, '@'},   {FI_DLR, '$'},
    {FI_LCBR, '{'}, {FI_LBRC, '['}, {FI_RBRC, ']'}, {FI_RCBR, '}'}, {FI_BSLS, '\\'},
};

// Number-row matrix rows (left, right): SYM's row 0 holds accents and
// typography, which have no "old way" worth hinting.
#define LEFT_NUMBER_ROW 0
#define RIGHT_NUMBER_ROW (MATRIX_ROWS / 2)

static uint8_t hint_seq    = 0;
static char    hint_symbol = 0;
static uint8_t hint_label  = 0;

static char symbol_for(uint16_t code) {
    for (uint8_t i = 0; i < ARRAY_SIZE(symbols); i++) {
        if (symbols[i].code == code) {
            return symbols[i].ascii;
        }
    }
    return 0;
}

static uint8_t label_for(uint16_t base) {
    switch (base) {
        case KC_A ... KC_Z:
            return 'A' + (base - KC_A);
        case FI_ODIA:
            return COACH_LABEL_ODIA;
        case FI_ADIA:
            return COACH_LABEL_ADIA;
        case FI_ARNG:
            return COACH_LABEL_ARNG;
        default:
            return 0;
    }
}

static void set_hint(char symbol, uint8_t label) {
    hint_symbol = symbol;
    hint_label  = label;
    hint_seq    = hint_seq == UINT8_MAX ? 1 : hint_seq + 1; // 0 = no hint yet
}

// Where is this keycode on SYM's rows 1-3? Returns false if it isn't there
// or if it is on the same physical key (Shift+, -> ; needs no hint).
static bool find_on_sym(uint16_t code, keypos_t pressed, keypos_t *found) {
    for (uint8_t row = 0; row < MATRIX_ROWS; row++) {
        if (row == LEFT_NUMBER_ROW || row == RIGHT_NUMBER_ROW) {
            continue;
        }
        for (uint8_t col = 0; col < MATRIX_COLS; col++) {
            const keypos_t pos = {.row = row, .col = col};
            if (keymap_key_to_keycode(_SYM, pos) == code) {
                if (row == pressed.row && col == pressed.col) {
                    return false;
                }
                *found = pos;
                return true;
            }
        }
    }
    return false;
}

static void check_old_way(uint16_t keycode, keyrecord_t *record) {
    if (keycode > 0xFF || get_highest_layer(layer_state | default_layer_state) != _BASE) {
        return;
    }
    const uint8_t mods  = get_mods() | get_oneshot_mods();
    const bool    shift = mods & MOD_MASK_SHIFT;
    const bool    altgr = mods & MOD_BIT(KC_RALT);
    if ((!shift && !altgr) || (mods & (MOD_MASK_CTRL | MOD_MASK_GUI | MOD_BIT(KC_LALT)))) {
        return; // plain typing or a shortcut
    }
    uint16_t code = keycode;
    if (shift) code |= QK_LSFT;
    if (altgr) code |= QK_RALT;

    const char symbol = symbol_for(code);
    keypos_t   pos;
    if (!symbol || !find_on_sym(code, record->event.key, &pos)) {
        return;
    }
    const uint8_t label = label_for(keymap_key_to_keycode(_BASE, pos));
    if (label) {
        set_hint(symbol, label);
    }
}

bool process_coach(uint16_t keycode, keyrecord_t *record) {
    if (!record->event.pressed) {
        return true;
    }
    if (keycode == COACH_TOG) {
        user_config.coach_on = !user_config.coach_on;
        user_config_save();
        set_hint(COACH_TOGGLE_FEEDBACK, user_config.coach_on);
        return false;
    }
    if (user_config.coach_on && !IS_ENCODEREVENT(record->event)) {
        check_old_way(keycode, record);
    }
    return true;
}

void coach_fill(shared_t *s) {
    s->hint_seq    = hint_seq;
    s->hint_symbol = hint_symbol;
    s->hint_label  = hint_label;
}

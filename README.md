# QMK keyboard configs

Personal QMK keymaps, kept as a [QMK External Userspace](https://docs.qmk.fm/newbs_external_userspace).
Every push builds the firmware in GitHub Actions; the `.uf2` files are attached to the
**latest** release.

- [Sofle Pro: Finnish layout](#sofle-pro-finnish-layout) (main keyboard)
- [PocketType](#pockettype)

## Sofle Pro: Finnish layout

A Mechboards Sofle Pro with an RP2040 controller, per-key RGB, two OLEDs and two encoders.
The keymap is built for a computer set to the **Finnish layout on both Windows and Linux**,
for programming, Finnish writing and numpad work.

Keymap: [`keyboards/mechboards/sofle/pro/keymaps/jaakkolipp`](keyboards/mechboards/sofle/pro/keymaps/jaakkolipp)

**Printable cheat sheet:** [`docs/cheatsheet.pdf`](docs/cheatsheet.pdf) (A4, all layers). Handy beside the keyboard while you learn the layout.

### What's new in v2.1

Backspace goes back where your fingers look for it.

| Area | Change |
|---|---|
| Backspace | The top-right key, at the end of the number row where an ANSI keyboard has it. Same spot on BASE, NUM, SYM and NAV. |
| Right thumb | Enter on the main key, Delete next to it. |
| `+ ? \` | No BASE key any more: SYM+H, SYM+Å and SYM+Ä (`+` is also on NUM). |
| NAV, SYM | F11 and F12 each moved one key down; SYM's `°` moved to the Tab spot, under `§`. |

### What's new in v2

A focused round of keymap improvements and polish. BASE, the thumbs, NUM and the knobs are unchanged.

| Area | Change |
|---|---|
| SYM | Follows the Finnish number row: the key **under a digit** types that digit's Shift symbol, one row lower its AltGr symbol. `(` is SYM+I because Shift+8 is `(`. |
| NAV | F1–F12 on the number row, like a laptop's Fn+digit; delete-word keys (Ctrl+Backspace / Ctrl+Delete) on the bottom corners. |
| FUN | Media, screenshot, lock and desktop keys now live in the right-hand block. |
| Switching hints | Optional: type a symbol the old way and the left screen shows where it is on SYM. Off by default; FUN `Coach` turns it on. |
| Overlay | New floating "hologram glass" look, a learning mode that shows layers instantly, and an opacity setting. |

### Layers

The images are generated from `keymap.c`, so they always match the firmware.
Yellow keys are held to reach the layer; empty keys fall through to the layer below.

| Layer | How to reach it | What it is for |
|---|---|---|
| **BASE** | default | Finnish QWERTY |
| **SYM** | hold right big thumb | every awkward Finnish character, with no dead keys |
| **NAV** | hold left big thumb | F-keys, arrows and editing; held modifiers on the left |
| **NUM** | tap the far-right thumb key (toggle) | numpad on the right; spreadsheet keys on the left |
| **FUN** | hold NAV + SYM | media, mouse keys, RGB, system |

![BASE](docs/layers/base.svg)

**BASE** keeps the normal Finnish QWERTY so laptop muscle memory still works. What changes:
- **Backspace** is the top-right key, at the end of the number row as on an ANSI keyboard. It stays there on NUM, SYM and NAV.
- The right thumb has **Enter**, with **Delete** next to it.
- `+ ? \` are on SYM (H, Å, Ä) instead of a BASE key.
- Esc sits top-left, Tab next to Q.
- The Caps position is Esc when tapped and Ctrl when held.
- Å is back to the right of P.
- Tapping both Shifts turns on **Caps Word**.

![SYM](docs/layers/sym.svg)

**SYM** follows one rule: the key **under a digit** gives that digit's **Shift** symbol, and one row lower gives its **AltGr** symbol. Anything printed on a Finnish number row is where you'd expect it:

| Digit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | + |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Top row (Shift) | `!` | `"` | `#` | `~`* | `%` | `&` | `/` | `(` | `)` | `=` | `?` |
| Home row (AltGr) | `'`* | `@` | `*`* | `$` | `=`* | `+`* | `{` | `[` | `]` | `}` | `\` |

\* Symbols you'd never use (¤, £, € and the empty AltGr spots) are swapped for frequent ones on strong home-row keys; `=` is on both G and P.

The `+` column is the Finnish key right of 0. On this board that spot is Backspace, so `?` and `\` sit under Backspace.

- **Bottom row:** `< > |` on Z X C (that key sits left of Z on a Finnish keyboard), and `` ` `` `^` `´` that type directly with no dead-key Space. `; : _` sit on `, . -`, exactly where Shift puts them, and `-` is on N for `->`.
- **Row 0** holds the real dead keys for é ü ñ è ê on the left and Finnish typography on the right: `€ – — ” ’`. `°` sits on the Tab spot, under `§`. On Linux these use the Finnish layout's own AltGr combinations; on Windows they use Alt+numpad codes.
- **Backspace** is top right as on every typing layer, and also on the Caps spot while SYM is held.

![NAV](docs/layers/nav.svg)

**NAV** layout:
- **F-keys** on the number row, like a laptop's Fn+digit: F1–F10 under 1–0. F11 and F12 run down the right edge, under Backspace.
- **Backspace** stays top right, so NAV + D (Ctrl) + Backspace deletes a word.
- **Arrows** form an inverted T. Home/End and PgUp/PgDn sit around them.
- **Left home row = GUI Alt Ctrl Shift** (plain held modifiers, no timing). For example: hold NAV + D + F, then tap → to select a word.
- **Bottom row:** Undo Cut Copy Paste Redo on the left; on the right, word jumps under ← and →, with **delete word** (Ctrl+Backspace, Ctrl+Delete) on the outer corners.
- **Modifiers with F-keys:** hold NAV and the modifier, then the F-key, e.g. Alt+F4 = NAV + S + 4.
- **Top row:** browser tabs, Back/Forward, and a "super Alt-Tab" key that holds Alt while you keep tapping.
- **OS-aware keys:** Redo, screenshot and desktop switching send the right shortcut for the current OS.

![NUM](docs/layers/num.svg)

**NUM** is a toggle, for longer data entry:
- **Turning NumLock on:** switching the layer on also turns the computer's NumLock on if it was off.
- **Thumbs:** 0 on the big thumb key with Enter next to it; the decimal key types `,` (Finnish). Backspace is top right.
- **Explicit keys:** `,`, `.` and `=` are on the right hand.
- **Left hand:** arrows, Home/End, F2 (edit cell) and Undo/Cut/Copy/Paste.

![FUN](docs/layers/fun.svg)

**FUN** layout:
- **Right hand:** media (Prev, Play, Next, Mute, Vol−, Vol+), screenshot, lock screen, calculator and desktop ← / →.
- **Left hand:** mouse keys, with GUI, Alt, Ctrl and Shift on the home row for Ctrl+click and the like.
- **Number row:** F13–F20 for app hotkeys. F21–F23 are left out on purpose: Linux maps them to touchpad on/off.
- **Also here:**
  - RGB controls
  - `Boot` (bootloader) and `EEClr`
  - the **OS** key, which cycles auto / Windows / Linux if detection guesses wrong
  - OLED on/off, overlay pin, the Claude nudge on/off, and **Coach** (switching hints)

**Layer lock:**
- The `Lock` thumb key keeps the current layer on after you let go.
- Press the layer key again to release it; it also turns off after a minute without typing.

**Encoders:**

| Layer | Left knob | Right knob |
|---|---|---|
| BASE | volume (press: mute) | scroll (press: play/pause) |
| NUM | ← → | ↑ ↓ |
| SYM | previous / next tab | zoom − / + |
| NAV | previous / next desktop | undo / redo |
| FUN | RGB mode | RGB brightness |

**Settings in [`config.h`](keyboards/mechboards/sofle/pro/keymaps/jaakkolipp/config.h):**
- On GNOME, uncomment `#define DESKTOP_GNOME` so desktop switching uses Ctrl+Alt+arrow (Windows and KDE use Ctrl+GUI+arrow).
- Caps Word is Finnish-aware:
  - Ö, Ä and Å count as letters.
  - `-` ends the word, so `EU-maa` stays correct.
  - `_` from SYM continues it, for `MAX_VALUE`.
  - `+` is never turned into `?`.

### OLEDs

![OLED screens](docs/oled/overview.png)

**Left half: status.**
- **Layer:** an icon and name. The header is inverted while the layer is locked.
- **Modifiers:** Shift, Ctrl, Alt and GUI, drawn solid while held. GUI shows the Windows logo or Tux depending on the detected OS; a line under it means the OS was set by hand.
- **Lock indicators:** `CAPS`, `WORD` (Caps Word) and `NUM`.
- **Typing speed.**
- **Switching hints** (off by default; FUN `Coach` turns them on and off, and the screen confirms with "coach ON/OFF"):
  - When you type a symbol the old way (Shift or AltGr + a key), the bottom of the screen shows it for about 3 seconds with the SYM key that types it, e.g. `(` over `SYM+I`.
  - No hint for `; : _`, because SYM uses the same keys as Shift for them.

**Right half: fun.**
- **Clock:** sent by the overlay app. Without the app it shows uptime.
- **Sauna-mittari:** a thermometer that heats up with your typing speed (0 wpm = 40 °C, 120 wpm = 110 °C). It steams from 40 wpm and shouts **LÖYLY** at 80+.
- **Claude Code panel:** takes over while a local Claude Code session is working. It shows:
  - `think`, or the running tool (`Bash`, `Edit`, `Read`…)
  - the turn time
  - the context-window fill
  - `+N` for other active sessions

  When Claude is waiting for your permission it blinks **WAIT!** and the underglow breathes amber. The amber glow shows even after the screens have gone to sleep.
- **Keystrokes** this session.

The screens sleep after a minute. To preview OLED changes on a PC without flashing, run `python tools/oled/preview.py`.

### RGB layer guide

On any layer except BASE, only the keys that do something on that layer light up, coloured by what they do:

| Colour | Keys |
|---|---|
| cyan | symbols |
| white | digits and F-keys |
| green | navigation |
| blue | editing |
| orange | modifiers |
| yellow | layer keys |
| purple | system |
| red | `Boot` / `EEClr` |

The underglow takes the layer colour. Caps Lock and Caps Word light the Shift keys red. RGB turns off after five minutes idle.

### On-screen layer overlay

[`tools/layer_overlay`](tools/layer_overlay) is a small Windows/Linux app. When you hold a layer key for 200 ms, that layer floats up at the bottom of the screen as see-through "hologram glass" keys, tinted by what each key does. It is click-through, never takes focus, and fades away when you let go.

![Overlay](docs/overlay/example_sym.png)

- **Locked layers** stay on screen. NUM shows a small corner badge instead.
- **Tray icon:** shows the layer colour. Click it, or press the FUN `Ovl` key, for a cheat sheet of every layer.
- **Tray options:**
  - **Show layers instantly (learning mode):** no 200 ms wait, handy while you learn the layout.
  - **Overlay opacity:** 100, 85, 70 or 55 %.
- **Live keymap:** the app reads the keymap from the keyboard over VIA, so remaps made in VIA show up too.
- **Clock and Claude status:** the app sends the time and the Claude Code status to the keyboard.

Install it once (needs Python 3.10+):

```sh
pip install ./tools/layer_overlay
python -m layer_overlay --install-autostart   # start at login
python -m layer_overlay                       # run now
```

- **Linux:**
  - **Permissions:** allow your user to open the keyboard:
    ```sh
    sudo cp tools/layer_overlay/linux/50-sofle-overlay.rules /etc/udev/rules.d/
    sudo udevadm control --reload-rules && sudo udevadm trigger
    ```
  - **Wayland:** the app runs itself through XWayland so it can stay on top (works on GNOME and KDE).
- **Windows:** nothing extra is needed. `--install-autostart` adds a login entry that starts without a console window.
- **Other options:**
  - `--sheet` opens the cheat sheet.
  - `--demo DIR` renders every layer to PNG.
  - `--state` prints what the keyboard reports.

#### Claude Code status on the keyboard

This works with Claude Code running on the same computer (CLI, IDE or desktop app).

```sh
python tools/claude_status/install.py --statusline
```

**What the installer does:**
- It adds async hooks to `~/.claude/settings.json` and keeps your existing settings. The file is backed up first.
- `--statusline` also adds the context-window bar, unless you already have a status line.
- `--uninstall` removes everything it added.

**What the hooks do:**
- They send only the event name, a hashed session id, the tool name and the notification type to the overlay app, over `127.0.0.1`.
- They never send prompts, file contents or command text.
- They print nothing and always succeed, so they can't affect Claude.

### Building and flashing

1. Download `mechboards_sofle_pro_jaakkolipp.uf2` from the latest release, or build it yourself (below).
2. Put one half into its bootloader. Any of these works:
   - double-tap the reset button
   - hold the top-left key (left half) or top-right key (right half) while plugging in USB
   - press `Boot` on FUN
3. Copy the `.uf2` to the `RPI-RP2` drive that appears.
4. Repeat for the other half.
5. Plug USB into the **left** half.

Build locally:

```sh
qmk config user.overlay_dir="$(realpath .)"
qmk compile -kb mechboards/sofle/pro -km jaakkolipp
```

**VIA:** VIA still works for quick experiments. A new firmware build resets VIA's stored keymap to `keymap.c`, so `keymap.c` stays the source of truth.

### Changing things

| To change… | Edit | Then |
|---|---|---|
| keys | `keymap.c` | push; CI rebuilds the firmware and redraws `docs/layers`, the cheat sheet PDF and the overlay data. To regenerate locally: `python tools/keymap/gen_layers.py --draw` |
| OLED graphics | `tools/oled/gen_gfx.py` | run `python tools/oled/gen_gfx.py` |
| OLED layout | `features/oled.c` | check with `python tools/oled/preview.py` |

**Repo layout:**

```
keyboards/mechboards/sofle/pro/keymaps/jaakkolipp/   keymap, config, features/*.c
modules/jaakkolipp/no_mechboards_oled/              drops the stock Mechboards OLED code
tools/keymap/        layer data + images generator
tools/oled/          OLED bitmap generator and PC preview
tools/layer_overlay/ overlay app and Claude Code hooks
tools/claude_status/ hook installer
docs/                generated images
archive/             previous Sofle keymaps
```

## PocketType

A small pocket-sized keyboard, aiming for few compromises despite its size and key count.
Config files are in [`keyboards/pockettype`](keyboards/pockettype).

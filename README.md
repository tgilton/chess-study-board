# ♟ Chess Study Board

A single-file, zero-dependency interactive chess board for **studying openings with a coach** — built for human-and-AI study sessions, not for playing against an engine.

![screenshot](docs/screenshot.png)

## What it is

An opening-repertoire study tool: a click-to-move board (full rules: castling, en passant, promotion), a running move record with navigation, and **plan-level annotations on the moves that matter**. Load a preset line, step through it, and each key move shows *why* it's played and what both sides are trying to do. The whole point: learn openings by playing through them and reading plans — not by memorizing trees.

## Features

- **Click-to-move** board with legal-move dots, capture rings, check and last-move highlighting
- **Move record** with click-to-jump navigation and ⌨ arrow keys
- **7 preset repertoire lines** with per-move plan commentary (London vs QGD / vs King's Indian, Caro-Kann Advance / Exchange / Panov, Scandinavian, Pirc) — edit `src/presets.json` to add your own
- **Import** — paste a PGN or FEN (e.g. from Lichess) and walk through your own games
- **⬇ .pgn download** and copy-PGN of the current position
- **✎ Mark mode** — circle squares to mark "the knight belongs here" without moving anything
- **Coach channel** — when opened inside [Hermes Agent](https://hermes-agent.nousresearch.com), the *Ask Hermes* button and per-move auto-report send the live position to an AI coach; outside Hermes it degrades gracefully
- **Persistent** — position, marks, and settings survive reload (localStorage)
- **Themed** — follows the host app's CSS variables, with standalone light fallbacks

No network, no build tools required to *use* it — `index.html` is fully self-contained (chess.js vendored in, presets inlined). Open it in any browser or drop it in a side panel.

## Layout

```
index.html            self-contained app (built — this is all you need)
src/template.html     app source
src/presets.json      study lines + annotations (data, not code)
vendor/chess.esm.js   vendored chess.js 1.0.0 (BSD-2)
build.py              python3 build.py  → regenerates index.html
games/                saved study sessions (.pgn)
```

## Editing study lines

1. Edit `src/presets.json` — each line is `{ moves: [SAN...], comments: {ply: "plan text"}, plan: "middlegame plans" }`
2. `python3 build.py`
3. Reload the page

## Why

Most opening tools assume you want an opponent or an encyclopedia. This assumes you want a **coach**: play the move yourself, see why, ask why. It grew out of real lessons — the preset annotations are the actual plans learned at the board.

## License

MIT (bundled chess.js is BSD-2-Clause, © Jeff Lywa).

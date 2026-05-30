# AoE2 DE — Spies & Market Intel

A mod (plus the research behind it) for surfacing two pieces of economic intel in
**Age of Empires II: Definitive Edition** that the game technically shows you but
makes you dig for:

1. **Enemy economy size**, derivable from the **Spies** tech cost (Castle + Imperial Age).
2. **Enemy market activity**, derivable from **live commodity price movement**.

## TL;DR — what's possible, and what this is

> **The original idea — auto-displaying a *computed* number in the top resource
> bar — is not possible with a published, installable mod.** AoE2 DE's UI mod
> system can reposition and restyle the HUD, but it can only bind widgets to a
> **fixed set of engine-provided values** (wood, food, population, idle…). There is
> no scripting / data-binding layer, and no slot for "derived enemy vill count" or
> "live market price." See [docs/FEASIBILITY.md](docs/FEASIBILITY.md) for the full
> evidence.

So this repo delivers the **maximal legitimate substitute** — a **string (tooltip)
mod**. Both data points already live on tooltips you hover; the game just makes you
do the mental math. This mod bakes the conversions directly into those tooltips:

| Feature | Vanilla | With this mod |
|---|---|---|
| Enemy vills via Spies | Hover Spies → read a gold cost → divide by 200 in your head | Spies tooltip shows the **÷200 conversion, a quick-read table, and the caveats** right there |
| Castle (discoverability) | — | Castle tooltip reminds you the Spies-read trick exists in Imp |
| Enemy market trades | Open your Market, eyeball price drift, infer | Market tooltip explains **the rate is global → a move you didn't cause is an enemy trading** |

It is **text-only, client-side, and ranked-safe**: it changes no game values, and
your opponent does not need it. The trade-off: tooltips are **static** — they can't
print the *current* computed number for you (the engine still renders the live cost
on the Spies button; the mod teaches you to read it instantly).

For a genuinely *live, computed* readout, the only legitimate paths are **external**
(CaptureAge while spectating, or post-game replay analysis). Those — and why
RAM-reading in your own ranked game is cheating — are in [docs/OVERLAYS.md](docs/OVERLAYS.md).

## Repo layout

```
mod/SpiesMarketIntel/        the installable mod (drop into mods/local/)
  info.json                  mod metadata
  THUMBNAIL.txt              placeholder → replace with Thumbnail.jpg to publish
  resources/en/strings/key-value/key-value-modded-strings-utf8.txt   (generated)
tools/
  build_mod.py               source-of-truth tooltips → generates the strings file
  spies_decoder.py           formula reference/calculator (no game interaction)
  package.py                 builds the website + local distribution zips
tests/
  test_formulas.py           verifies the numbers baked into the tooltips
docs/
  FEASIBILITY.md             per-feature verdict + the technical why, with sources
  TESTING.md                 how to install & test locally (Windows/Steam paths)
  PUBLISHING.md              how to publish to the mod portal + ranked-safety
  OVERLAYS.md                external/live alternatives (CaptureAge, replay parsers) + legality
  RESEARCH-SOURCES.md        consolidated source list
```

## Quickstart

```bash
# regenerate the mod's strings file from the readable source
python3 tools/build_mod.py

# sanity-check the Spies/Market formulas behind the tooltips
python3 tests/test_formulas.py

# decode a Spies cost you saw in a game
python3 tools/spies_decoder.py 19400          # -> ~97 enemy civilian units
python3 tools/spies_decoder.py --market       # market price reference card

# build distributable zips (dist/)
python3 tools/package.py
```

Then follow [docs/TESTING.md](docs/TESTING.md) to load it in-game, and
[docs/PUBLISHING.md](docs/PUBLISHING.md) to publish.

## Note on authoring platform

The mod is plain UTF-8 text + JSON, so it's authored here on macOS. AoE2 DE itself
runs on Windows/Xbox — testing and the local `mods/` folder live there. Paths in
the docs are the Windows/Steam paths.

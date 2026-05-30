# Testing the mod locally

AoE2 DE runs on Windows/Xbox. These are the Windows/Steam steps.

## 1. Build the strings file

From the repo root:

```bash
python3 tools/build_mod.py
```

This writes `mod/SpiesMarketIntel/resources/en/strings/key-value/key-value-modded-strings-utf8.txt`.

## 2. Find your local mods folder

```
C:\Users\<USERNAME>\Games\Age of Empires 2 DE\<STEAM_ID#>\mods\
```

It contains `local\` (your dev mods) and `subscribed\` (downloaded mods).

> Reference for the vanilla string IDs / folder layout to copy from:
> `C:\Program Files (x86)\Steam\steamapps\common\AoE2DE\resources\`

## 3. Install the mod

Copy the whole folder so you end up with:

```
…\mods\local\SpiesMarketIntel\
    info.json
    resources\en\strings\key-value\key-value-modded-strings-utf8.txt
```

(`python3 tools/package.py` also produces `dist/SpiesMarketIntel-local.zip` — just
extract it into `…\mods\local\`.)

## 4. Enable it in-game

1. Launch AoE2 DE → **Settings (cog) → Mods → Mod Manager**.
2. The mod appears under the **My Mods** tab automatically. If it doesn't, click
   **Import Local Mods**.
3. Enable it. **Restart the game** (string mods load at startup).

## 5. Verify the tooltips

| Where | What to look for |
|---|---|
| **Castle** (build menu, Imperial) | "IMPERIAL AGE TRICK" line at the bottom of the extended tooltip |
| **Spies** tech (inside a Castle, Imperial) | "ENEMY ECONOMY READOUT" block with the ÷200 table |
| **Market** (build menu) | "READING ENEMY TRADES" block |

Cross-check the *live* number against the formula tool, e.g. if Spies shows
**19400** gold:

```bash
python3 tools/spies_decoder.py 19400    # -> ~97 enemy civilian units
```

## Gotchas

- **Game language must match a shipped language.** This mod ships `en` only, so set
  the game to English (or add your language — see below). In another language the
  vanilla tooltip shows (no harm, just no enrichment).
- **A game patch can auto-disable mods** — re-enable in the Mod Manager after updates.
- **Don't combine with a data mod in the same folder** — string/UI + data mods in
  one mod cause loading problems. Keep this as its own mod.
- Edited a tooltip? Re-run `build_mod.py`, copy the file over, and **restart** (string
  changes don't hot-reload).

## Adding another language (e.g. Spanish)

1. Get the vanilla string for each ID in that language from the game's
   `resources\<lang>\strings\key-value\key-value-strings-utf8.txt`.
2. In `tools/build_mod.py`, add a `"es": """…"""` entry next to `"en"` for each ID
   (vanilla text translated + the intel block translated).
3. Re-run `python3 tools/build_mod.py` — it writes a file per language present.

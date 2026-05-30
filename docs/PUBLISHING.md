# Publishing to the mod portal

Two routes, both require signing in with an **Xbox Live** account. Test locally
first ([TESTING.md](TESTING.md)).

## Before you publish

- [ ] `python3 tools/build_mod.py` run; tooltips verified in-game.
- [ ] `Thumbnail.jpg` added to the mod root (square, **.jpg** — `.png` fails to
      upload). Replace `THUMBNAIL.txt`.
- [ ] `info.json` `Author` / `Title` / `Description` set the way you want them
      public. (`Description` must be a single line; use `<p>`/`<br>` for breaks.)

## Route A — in-game (simplest)

1. **Settings (cog) → Mods → Mod Manager → My Mods**.
2. Select **SpiesMarketIntel** → **Publish Mod**.
3. Fill title / description / preview → **Publish Now**. A green check = success.
4. Updating later: select the mod → **Update Mod**.

## Route B — website

1. Sign in at **ageofempires.com** (Xbox Live) → **Mods → Submit a mod**.
2. Build the upload archive: `python3 tools/package.py` → `dist/SpiesMarketIntel-website.zip`.
   - The zip has the **`resources` tree at its root** (no wrapping folder) — this
     is what the uploader expects. `info.json` at root is fine/optional.
3. Fill the form, upload the zip, submit (can take a few minutes to appear).
4. Updating later: open your mod → **Edit** → upload a new full zip.

Publishing appears to be effectively immediate (no documented human review gate).

## Choosing the mod type

This is a **User Interface / strings** mod (it only edits text under
`resources/<lang>/strings/…`). Select the UI/visual category, **not** Data Mod.
Do not bundle it with a `.dat` data mod.

## Ranked-safety (important)

| Mod kind | Usable in ranked matchmaking? |
|---|---|
| **String / UI / graphics / sound** (client-side, local-only) | **Yes** — applies only to you; opponent doesn't download it |
| **Data mod** (`.dat`, balance/stats) | **No** — the engine requires *all* players to run the identical data file ("Everyone must run the same version of this data file"); custom/unranked lobbies only |

This mod is **client-side text** → ranked-safe and asymmetric (you can run it, your
opponent need not). It changes **no game values**.

Honest caveat: there is no single crisp official policy doc — ranked is enforced
*technically* (client-side vs synced data) plus the in-game data-version-mismatch
error. Info-surfacing visual mods (range rings, idle markers) are *community-debated*
as borderline, with no reliable enforcement either way. This mod only re-states
information the game already gives you on a tooltip, which is about as
uncontroversial as it gets — but tournament admins set their own rules, so check an
event's ruleset if you're competing. See [RESEARCH-SOURCES.md](RESEARCH-SOURCES.md).

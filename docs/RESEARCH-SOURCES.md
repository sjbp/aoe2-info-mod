# Research sources

Consolidated sources behind [FEASIBILITY.md](FEASIBILITY.md), [PUBLISHING.md](PUBLISHING.md),
and [OVERLAYS.md](OVERLAYS.md). Confidence noted where a claim rests on community
rather than official sources.

## Mod system / UI capabilities
- AoE2 DE UGC modding guide — https://ugc.aoe2.rocks/mods/ · https://github.com/Divy1211/AoE2DE_UGC_Guide
- Real `resourcepanel` widget JSON (shows static layout, fixed `Name` slots) — https://github.com/raknarrok/aoe2de/blob/master/resourcepanel_1.json
- widgetui modding threads — https://forums.ageofempires.com/t/ui-modding-widgetui-controlgroups-playername/82973 · https://forums.ageofempires.com/t/widgetui-json-modding-support/65172
- Example UI mods (cosmetic only) — https://github.com/daniazar/dani-ui-age2de · https://github.com/Ch4nKyy/age2de-ui
- XS scripting scope (no HUD rendering) — https://www.forgottenempires.net/age-of-empires-ii-definitive-edition/xs-scripting-in-age-of-empires-ii-definitive-edition
- Return of Rome mod-update notes (new JSONs are asset/definition only) — https://support.ageofempires.com/hc/en-us/articles/15607286588948-Return-of-Rome-Mod-Updates

## Spies tech formula
- Spies (Age of Empires II) — https://ageofempires.fandom.com/wiki/Spies_(Age_of_Empires_II) · https://liquipedia.net/ageofempires/Spies
- Treason (fixed 400g, NOT villager-scaled) — https://ageofempires.fandom.com/wiki/Treason
- Pro "count enemy vills via Spies price" trick — https://aoezone.net/threads/fast-1v1-trick-to-know-how-many-villagers-your-enemy-has.135040/

## Market mechanics
- Market (Age of Empires II) — global rate, ±2 per 100, start rates, fee, bounds — https://ageofempires.fandom.com/wiki/Market_(Age_of_Empires_II)
- Market exchange-rate math — https://aok.heavengames.com/university/strategy/statistics/market-exchange-rates/
- Trade mechanics — https://www.aoe2database.com/trade_mechanics/en

## Publishing & ranked policy
- UGC guide (folder layout, info.json, publish flows) — https://ugc.aoe2.rocks/mods/
- Steam "How to Make/Upload Mods" (Thumbnail.jpg, AdvancedGenieEditor) — https://steamcommunity.com/sharedfiles/filedetails/?id=2690998749
- Website zip layout (resources at root, no wrapper) — https://steamcommunity.com/app/813780/discussions/4/2260186248422853070/
- Data-version-mismatch enforcement / Update 51737 — https://www.ageofempires.com/news/aoeiide-update-51737/
- Mods in ranked discussion (visual = local/ok, data = synced) — https://forums.ageofempires.com/t/can-any-mods-be-used-in-ranked-play/200263 · https://aoezone.net/threads/questionable-mods-and-tournament-rules.170194/

## String / tooltip modding
- How to mod in-game strings (file path, ID+quoted-string format) — https://forums.ageofempires.com/t/how-to-mod-in-game-strings/64398
- Canonical DE English string table (source for the IDs used here) — https://github.com/sgjsakura/AOE2DE-Localization
- Improved Extended Tooltips (proves tooltips are static; author typed stats by hand) — https://forums.ageofempires.com/t/mod-showcase-improved-extended-tooltips/83842
- Maximum Advantage UI (always-visible info; UI-layout only) — https://forums.ageofempires.com/t/mod-allyourbase-maximum-advantage-ui/95826

## Overlays / live tools / legality
- CaptureAge docs (spectator; cheats-required for own live game) — https://captureage.com/docs/cade-latest
- World's Edge + CaptureAge partnership — https://www.ageofempires.com/news/we-and-ca-partnership/
- Cheats disabled in all MP/ranked — https://support.ageofempires.com/hc/en-us/articles/10091280315924-Taunts-Cheats
- Code of Conduct ("tampering") — https://www.ageofempires.com/code-of-conduct/
- Cheating & security of AoE2 DE (RAM reading is trivial/under-enforced) — https://aoezone.net/threads/cheating-and-security-of-aoe-ii-de.177839/
- Manual build-order + match-data overlay (allowed, no state reading) — https://forums.ageofempires.com/t/aoe2-overlay-with-build-orders-29-from-hera-included-and-match-data/205494
- Replay parsers — aoc-mgz https://github.com/happyleavesaoc/aoc-mgz · mgz-fast https://github.com/AoEInsights/mgz-fast · recanalyst (no mid-game state) https://github.com/goto-bus-stop/recanalyst · recage https://github.com/genie-js/recage · MgxParser https://github.com/lichifeng/MgxParser · aoe2rec https://github.com/aoe2ct/aoe2rec

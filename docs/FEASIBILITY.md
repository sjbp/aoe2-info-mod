# Feasibility analysis

The two requested features and whether they can be built as a **published,
installable AoE2 DE mod**. Short version: the *intent* is achievable; the literal
"live computed number in the top bar" is not. Sources in
[RESEARCH-SOURCES.md](RESEARCH-SOURCES.md).

---

## The hard constraint (applies to both features)

A published mod can be a **data mod**, **graphics mod**, **UI mod**, **sound mod**,
or **content** (random maps / scenarios / campaigns). None of these can add a
**custom, dynamically-computed value** to the HUD:

- The DE UI is modded through static layout JSON under `…/widgetui/`
  (`resourcepanel.json`, `commandpanel.json`, etc.). Widgets have `Type`, `Name`,
  `ViewPort`, `ZPlane`, `StateMaterials`, `ChildWidgets` — **no expression, formula,
  binding-path, or script field.**
- Live values appear only because the C++ engine pushes data into a **fixed set of
  named slots** it recognizes (`Wood`, `WoodStorage`, `Population`, `Idle`,
  `AgeBar`, …). A modder can move/restyle/hide/duplicate those, and swap static
  assets (icons, materials, sounds, hotkeys). A modder **cannot** create a new
  widget bound to a value the engine doesn't already compute and expose.
- The only scripting exposed to mods is **XS** (random-map / AI / scenario
  triggers). XS can *read* game state but **cannot render to the player's HUD** —
  its only text output is chat. RMS is similar.

> **Conclusion:** there is no mechanism in the published-mod system to read the
> Spies cost (or the market rate) and display a *derived* number live in the top
> bar. That capability exists only in **external** tools (see OVERLAYS.md).

---

## Feature 1 — Enemy villager count from the Spies tech

**The mechanic is real and exploitable** (this is a known pro trick):

- Spies (Random Map, **Castle + Imperial Age**, ~instant) costs **200 gold per
  enemy civilian unit**, clamped to **[200, 30000]**.
- "Civilian unit" = **Villagers + Trade Carts + Fishing Ships + Trade Cogs +
  Flemish Militia** (those converted from Villagers), **summed over all non-allied
  enemies** (allies count too if teams aren't locked).
- The displayed cost reflects the **current** count when you view it → hover Spies,
  read the cost, and:

  ```
  enemy civilian units = Spies cost / 200      (valid 1..149)
  30000 gold  →  150+ (capped; exact count hidden above 150)
  ```

- **Caveats:** the divisor counts *all* civilian types (trade/fishing inflates it);
  **Chinese** get Spies 15% cheaper (~170/unit, cap ~25500), which breaks the clean
  ÷200. "Treason" (Regicide) is a *different*, fixed 400-gold ability — it does
  **not** scale with villagers.

**Verdict:** ⚠️ **Partial via a mod.** A mod cannot auto-display the derived count
in the top bar. It **can** rewrite the Spies (and Castle) tooltip to embed the
÷200 conversion + table + caveats, so a hover gives you the answer instantly. The
live cost number itself is still engine-rendered on the Spies button. ✅ This is
what the mod does. For a true auto-readout, see OVERLAYS.md.

---

## Feature 2 — Live market prices in the top bar

**The mechanic is real**, and price moves *do* leak enemy activity:

- The market **exchange rate is global** — one shared value per commodity for the
  whole game (only the per-player 30% fee differs).
- Every trade is exactly 100 units and moves the rate **−2 (sell)** or **+2 (buy)**.
  Start rates per 100: **wood 100, food 115, stone 130**; floor 20, ceiling 9999.
- Because it's global, a price move **you didn't cause** means *someone* traded.
  Attribution is **anonymous**: in a 1v1 where you aren't trading, every move is
  your opponent; in team games you can't tell which enemy, and ally trades pollute
  the signal. You also must own a Market and open its panel to read the price.

**Verdict:** ⚠️ **Partial via a mod.** A mod cannot add a live price ticker to the
top bar (no engine slot, no scripting). It **can** rewrite the Market tooltip to
explain the global-rate signal so you actually use it. ✅ This is what the mod does.
A live numeric ticker is only possible with an external spectator overlay
(OVERLAYS.md), which doesn't work in your own ranked game.

---

## What the shipped mod is

A **string/tooltip mod** overriding four vanilla string IDs:

| ID | Vanilla string | Override |
|---|---|---|
| `8408` | Spies/Treason short rollover | + one-line ÷200 tip |
| `28408` | Spies/Treason extended help | + "Enemy economy readout" block (formula, table, caveats) |
| `26161` | Market building | + "Reading enemy trades" block (global rate, ±2 per 100) |
| `26142` | Castle building | + "Imperial Age trick" pointer to the Spies read |

Ranked-safe (client-side text, no synced data change), opponent doesn't need it,
English for now (the build script supports adding more languages).

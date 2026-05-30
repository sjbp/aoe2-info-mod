# Live computed readouts — the external-tool alternatives

A mod can't show a *live computed* number in the HUD (see
[FEASIBILITY.md](FEASIBILITY.md)). If you want an actual auto-updating "enemy = 97
vills" / live market ticker, that only exists **outside** the game. Here's the
honest landscape, ranked by legitimacy.

## ✅ Legitimate

### 1. CaptureAge — but only when spectating
The officially-endorsed (World's Edge + Microsoft) advanced spectator client. It
reads the live `.aoe2record` stream and renders a rich overlay: all players'
resources, populations, completed research, etc.

- **Works** when you **spectate** someone else's game, or **watch a replay**.
- For **your own live game** it only works **with cheats enabled in the lobby** —
  and cheats are **disabled in all Ranked / Quick Match** modes. So **CaptureAge
  gives you nothing in your own ranked games.** No public SDK/plugin/API.

> Use it to study pros' games or your own replays — not to get an edge live.

### 2. Post-game replay analysis
`.aoe2record` / `.mgz` files are fully fair game to parse after a match. Mature
open-source parsers:

| Parser | Lang | Notes |
|---|---|---|
| [`aoc-mgz`](https://github.com/happyleavesaoc/aoc-mgz) | Python | most complete; players, civs, actions, chat, postgame stats |
| [`mgz-fast`](https://github.com/AoEInsights/mgz-fast) | Python | stripped-down, powers AoE2Insights |
| [`recage`](https://github.com/genie-js/recage) | Node.js | |
| [`recanalyst`](https://github.com/goto-bus-stop/recanalyst) | PHP | |
| [`MgxParser`](https://github.com/lichifeng/MgxParser) | C++ | tested on 200k+ records |
| [`aoe2rec`](https://github.com/aoe2ct/aoe2rec) | Rust | |

**Catch:** replays store the **initial state + an action stream**, *not* periodic
state snapshots — so per-moment economy/resources require re-simulating the game,
which these parsers don't fully do. Great for build orders, APM, decisions, civ
picks; not a turnkey "vills over time" graph.

### 3. Manual / metadata overlays (allowed, even in tournaments)
Transparent always-on-top windows that show **static build orders** (you advance
them manually) + **match/ladder metadata** pulled from public APIs (aoe2.net /
aoe2insights). These **don't read game state**, so they're accepted (some are
explicitly allowed in tournaments, viewed via spectator mode). You could build a
small reference card here (e.g. the Spies ÷200 table + market price steps) — but
that's exactly what this mod already puts on the in-game tooltip.

## ⛔ Not legitimate (don't build this)

**Reading your own client's RAM to surface hidden state during your own ranked
game.** Technically trivial (each client holds full game state in RAM), historically
under-enforced — but it's **information cheating**: against fair play and the Code of
Conduct's "tampering" clause, and the DE client ships an integrity check
("Tampering detected. Please restart the application"). Weakly enforced ≠ allowed.
This repo deliberately does **not** implement it.

## Bottom line

| You want… | Legitimate path |
|---|---|
| Glance-able intel **while you play ranked** | **This mod** (tooltips) — instant mental math, no cheating |
| Live computed overlay of a game you're **watching** | **CaptureAge** (spectator) |
| Deep numbers **after** the game | **Replay parsers** (post-game) |
| Auto computed overlay in **your own ranked game** | **None** — would require cheating |

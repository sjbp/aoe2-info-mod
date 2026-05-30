#!/usr/bin/env python3
"""
Build the AoE2 DE "Spies & Market Intel" strings mod.

A strings mod overrides in-game text by writing numeric-ID key/value lines to:
  <mod>/resources/<lang>/strings/key-value/key-value-modded-strings-utf8.txt

This file is the single source of truth for the enriched tooltips. Authoring the
long tooltips here as readable multi-line text - and generating the one-line,
'\\n'-escaped game file from it - avoids hand-escaping mistakes and lets us fan the
same overrides out to several game languages.

The string IDs below were taken from the canonical DE English string table; each
override REPRODUCES the vanilla text and APPENDS an intel block, so vanilla token
substitution (<cost>, <hp>, <attack>, ...) is preserved.

Run:  python3 tools/build_mod.py
"""
import os

MOD_ROOT = os.path.join(os.path.dirname(__file__), "..", "mod", "SpiesMarketIntel")

# Each entry overrides one vanilla string ID. Text is authored readably (real
# newlines); blank lines become paragraph breaks in-game. We only ship languages
# we actually translate - for any other game language, the vanilla string shows.
ENTRIES = [
    {
        "id": 8408,
        "note": "Spies/Treason - short rollover (button name line).",
        "text": {
            "en": "Research Spies/Treason (See enemies' LOS / the King). Tip: Spies cost / 200 = total enemy civilian units.",
        },
    },
    {
        "id": 28408,
        "note": "Spies/Treason - extended help. Adds the enemy-economy readout.",
        "text": {
            "en": """Research <b>Spies/Treason<b> (Cost: 200 per enemy villager for Spies / 400 per use for Treason) (time: 1)
Spies (Random Map games) reveals all enemy units and buildings by showing you their line of sight. The total cost is 200 gold per enemy civilian unit.

Treason (Regicide games) reveals the position of all enemy Kings to your team for a few seconds. The Kings appear on the mini-map as a flashing X. Each time you choose Treason, 400 gold is immediately deducted from your stockpile.

<b>ENEMY ECONOMY READOUT<b>
You do not need to research it - just hover to read the live cost, then:
enemy civilian units = Spies cost / 200
Quick read: 2000=10, 6000=30, 10000=50, 20000=100, 30000=150+ (capped).
Counts every non-allied enemy's civilians: Villagers, Trade Carts, Fishing Ships, Trade Cogs and Flemish Militia - so heavy trade or fishing inflates the number.
The cost caps at 150 units (30000 gold); above that you only learn 150+.
If a counted enemy is Chinese, Spies is 15% cheaper (about 170 per unit), so dividing by 200 slightly under-counts.""",
        },
    },
    {
        "id": 26161,
        "note": "Market building - adds how to read enemy trades from price moves.",
        "text": {
            "en": """Build <b>Market<b> (<cost>)
Used to buy and sell resources, trade with other players by land, and research trade technologies. Required to send resources to other players. Enables you to see the line of sight of your allies.<i> Upgrades: line of sight (Town Center); hit points, armor (University); more resistant to Monks (Monastery).<i>
<hp> <attack> <armor> <piercearmor> <range>.<hp>
Class: Building; Tags: Building; Build Time: 60; LOS: 6; Search radius: 6.

<b>READING ENEMY TRADES<b>
The exchange rate is global - shared by every player. Each 100-unit trade nudges it: selling drops the price about 2 gold, buying raises it about 2 gold.
Watch your own buy/sell prices: a drop you did not cause means someone SOLD that resource; a rise means someone BOUGHT it. In a 1v1 where you are not trading, every move is your opponent.
Start rates per 100: wood 100, food 115, stone 130. Rate floor 20, ceiling 9999.""",
        },
    },
    {
        "id": 26142,
        "note": "Castle - points players to the Spies eco trick in Imperial Age.",
        "text": {
            "en": """Build <b>Castle<b> (<cost>)
Used to train and upgrade your unique unit, build Trebuchets, and research technologies. Automatically attacks enemies within range. Units can garrison inside for protection. Archers and Villagers provide additional projectiles. Provides 20 population. Cannot be converted by enemy Monks.<i> Upgrades: production speed (Castle); line of sight (Town Center); hit points, armor, accuracy (University); attack, range (Blacksmith); attack, range (Castle).<i>
<hp> <attack> <armor> <piercearmor> <range> <garrison>.<hp>
Class: Building; Tags: Building, Castle; Build Time: 200; Reload time: 2; Projectile speed: 7; Accuracy: 100%; Min range: 1; LOS: 11; Search radius: 10.

<b>IMPERIAL AGE TRICK<b>
With this Castle in the Imperial Age, hover the Spies technology to read your enemy's economy: Spies cost / 200 = total enemy civilian units.""",
        },
    },
]


def encode(text):
    """Collapse readable multi-line text into one physical line using literal \\n."""
    lines = [ln.rstrip() for ln in text.strip("\n").split("\n")]
    return "\\n".join(lines)


def languages():
    langs = set()
    for e in ENTRIES:
        langs.update(e["text"].keys())
    return sorted(langs)


def build():
    root = os.path.abspath(MOD_ROOT)
    for lang in languages():
        out_dir = os.path.join(root, "resources", lang, "strings", "key-value")
        os.makedirs(out_dir, exist_ok=True)
        out_file = os.path.join(out_dir, "key-value-modded-strings-utf8.txt")
        lines = []
        for e in ENTRIES:
            if lang in e["text"]:
                lines.append('{} "{}"'.format(e["id"], encode(e["text"][lang])))
        with open(out_file, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print("wrote {} ({} overrides)".format(os.path.relpath(out_file, root), len(lines)))


if __name__ == "__main__":
    build()

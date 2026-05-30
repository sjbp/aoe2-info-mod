#!/usr/bin/env python3
"""
Spies eco reader + Market trade helper - a reference/teaching calculator.

This does NOT touch the game. It reproduces the public formulas so you can sanity
-check the numbers baked into the mod's tooltips (see tests/test_formulas.py).

Spies (Random Map, Castle + Imperial Age): cost = 200 gold per enemy CIVILIAN unit
(Villagers + Trade Carts + Fishing Ships + Trade Cogs + Flemish Militia), summed
over all non-allied enemies, clamped to [200, 30000]. Chinese pay 15% less.

Usage:
  python3 tools/spies_decoder.py 19400           # cost -> enemy civ units
  python3 tools/spies_decoder.py 19400 --chinese
  python3 tools/spies_decoder.py --units 97      # enemy civ units -> cost
  python3 tools/spies_decoder.py --market        # market price reference
"""
import sys

PER_UNIT = 200
PER_UNIT_CHINESE = 170          # 200 * 0.85
MIN_COST = 200
MAX_UNITS = 150
MAX_COST = 30000                # 150 * 200
MAX_COST_CHINESE = 25500        # 150 * 170


def cost_from_units(units, chinese=False):
    per = PER_UNIT_CHINESE if chinese else PER_UNIT
    cap = MAX_COST_CHINESE if chinese else MAX_COST
    if units < 1:
        return MIN_COST
    return min(units * per, cap)


def units_from_cost(cost, chinese=False):
    """Return an int count, or the string '150+' when the cost is capped."""
    per = PER_UNIT_CHINESE if chinese else PER_UNIT
    cap = MAX_COST_CHINESE if chinese else MAX_COST
    if cost >= cap:
        return "150+"
    return round(cost / per)


MARKET_REFERENCE = """Market trade reference (AoE2 DE)
  Exchange rate is GLOBAL - shared by every player; only the 30% fee is per-player.
  Each 100-unit trade moves the rate by +2 (someone BOUGHT) or -2 (someone SOLD).
  Start rates per 100:  wood 100   food 115   stone 130
  Default sell / buy:   wood 70/130   food 81/150   stone 91/169
  Rate floor 20, ceiling 9999.
  Reading it: a price move you did not cause is an enemy (or ally) trading.
  In a 1v1 where you are not trading, every move is your opponent."""


def main(argv):
    args = argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    if args[0] == "--market":
        print(MARKET_REFERENCE)
        return 0
    chinese = "--chinese" in args
    args = [a for a in args if a != "--chinese"]
    if args and args[0] == "--units":
        units = int(args[1])
        cost = cost_from_units(units, chinese)
        print("{} enemy civilian units -> Spies cost {} gold{}".format(
            units, cost, " (Chinese)" if chinese else ""))
        return 0
    cost = int(args[0])
    units = units_from_cost(cost, chinese)
    label = "Chinese pricing" if chinese else "standard pricing"
    if units == "150+":
        print("Spies cost {} gold -> 150+ enemy civilian units (capped; exact count hidden) [{}]".format(cost, label))
    else:
        print("Spies cost {} gold -> ~{} enemy civilian units [{}]".format(cost, units, label))
        print("  (civilians = Villagers + Trade Carts + Fishing Ships + Trade Cogs + Flemish Militia, summed over all non-allied enemies)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

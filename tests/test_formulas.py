#!/usr/bin/env python3
"""Plain-stdlib tests (no pytest needed):  python3 tests/test_formulas.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import spies_decoder as sd  # noqa: E402


def check(name, got, want):
    ok = got == want
    print("[{}] {}: got {!r} want {!r}".format("ok" if ok else "FAIL", name, got, want))
    return ok


def main():
    ok = True
    # cost_from_units
    ok &= check("1 unit -> 200", sd.cost_from_units(1), 200)
    ok &= check("0 units -> min 200", sd.cost_from_units(0), 200)
    ok &= check("10 units -> 2000", sd.cost_from_units(10), 2000)
    ok &= check("50 units -> 10000", sd.cost_from_units(50), 10000)
    ok &= check("100 units -> 20000", sd.cost_from_units(100), 20000)
    ok &= check("150 units -> 30000", sd.cost_from_units(150), 30000)
    ok &= check("151 units -> capped 30000", sd.cost_from_units(151), 30000)
    ok &= check("10 units chinese -> 1700", sd.cost_from_units(10, chinese=True), 1700)
    ok &= check("150 units chinese -> cap 25500", sd.cost_from_units(150, chinese=True), 25500)
    # units_from_cost  (these mirror the tooltip's quick-read table)
    ok &= check("19400 -> 97", sd.units_from_cost(19400), 97)
    ok &= check("2000 -> 10", sd.units_from_cost(2000), 10)
    ok &= check("6000 -> 30", sd.units_from_cost(6000), 30)
    ok &= check("10000 -> 50", sd.units_from_cost(10000), 50)
    ok &= check("20000 -> 100", sd.units_from_cost(20000), 100)
    ok &= check("30000 -> 150+", sd.units_from_cost(30000), "150+")
    ok &= check("40000 -> 150+", sd.units_from_cost(40000), "150+")
    ok &= check("1700 chinese -> 10", sd.units_from_cost(1700, chinese=True), 10)
    print("\n" + ("ALL PASS" if ok else "SOME FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

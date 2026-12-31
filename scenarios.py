"""Mayor's checks: a demo for the road network lesson.

Run: python3 scenarios.py

Prints PASS when every check matches the contract, else FAIL.
In the starter, the reverse-direction checks fail because
build_network stores each road in one direction only, and the
travel_time checks fail because travel_time is stubbed.
"""

import os

from road_network import build_network, is_reachable, load_roads, travel_time

HERE = os.path.dirname(os.path.abspath(__file__))


def safe_travel_time(network, start, end):
    try:
        return travel_time(network, start, end)
    except NotImplementedError:
        return "NOT IMPLEMENTED"


def check(name, got, want):
    ok = got == want
    print(("PASS" if ok else "FAIL") + "  " + name + ": got " + repr(got)
          + ", want " + repr(want))
    return ok


def main():
    network = build_network(load_roads(os.path.join(HERE, "roads.json")))
    results = []
    print("Mayor's checks")
    print("Chain, forward:  Alder -> Cedar")
    results.append(check("is_reachable(Alder, Cedar)",
                         is_reachable(network, "Alder", "Cedar"), True))
    print("Chain, reverse:  Cedar -> Alder")
    results.append(check("is_reachable(Cedar, Alder)",
                         is_reachable(network, "Cedar", "Alder"), True))
    print("Chain, travel time both ways (any valid path)")
    results.append(check("travel_time(Alder, Cedar) in {25, 70, 80, 95}",
                         safe_travel_time(network, "Alder", "Cedar") in {25, 70, 80, 95},
                         True))
    results.append(check("travel_time(Cedar, Alder) in {25, 70, 80, 95}",
                         safe_travel_time(network, "Cedar", "Alder") in {25, 70, 80, 95},
                         True))
    print("Two paths, Alder to Elm: direct 50, via Birch 25")
    results.append(check("travel_time(Alder, Elm) in {25, 50, 70}",
                         safe_travel_time(network, "Alder", "Elm") in {25, 50, 70},
                         True))
    print("Two paths, Elm to Alder: direct 50, via Birch 25")
    results.append(check("travel_time(Elm, Alder) in {25, 50, 70}",
                         safe_travel_time(network, "Elm", "Alder") in {25, 50, 70},
                         True))
    print("Zero-minute road: Elm -> Fern")
    result = safe_travel_time(network, "Elm", "Fern")
    results.append(check("travel_time(Elm, Fern) is 0, not None",
                         result, 0))
    print("Isolated town: Alder -> Hill")
    results.append(check("is_reachable(Alder, Hill)",
                         is_reachable(network, "Alder", "Hill"), False))
    results.append(check("travel_time(Alder, Hill) is None",
                         safe_travel_time(network, "Alder", "Hill"), None))
    print("Same town: Alder -> Alder")
    results.append(check("travel_time(Alder, Alder)",
                         safe_travel_time(network, "Alder", "Alder"), 0))
    print("Overall: " + ("PASS" if all(results) else "FAIL"))


if __name__ == "__main__":
    main()

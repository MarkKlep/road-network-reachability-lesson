# Debug a Road Network Reachability Bug

## Run

```
python3 -m unittest test_road_network
python3 scenarios.py
```

## Contract

Data is `roads.json`: a JSON list of road records
`{"from": "<town>", "to": "<town>", "minutes": <non-negative int>}`.
Towns are strings. Data is in-memory only after loading; nothing
persists between runs.

API in `road_network.py` (standard library only, Python 3.11+):

- `load_roads(path)` returns a list of records.
- `build_network(records)` returns an adjacency dict
  `{town: [(neighbor, minutes), ...]}`.
- `is_reachable(network, start, end)` returns a bool.
- `travel_time(network, start, end)` returns an int or None.

## The bug

`build_network` stores each road in one direction only
(from -> to), so `is_reachable` misses every reverse direction.
Roads are bidirectional: fix `build_network` to add the reverse
connection for every road.

## The follow-up: travel_time

Implement `travel_time` with a recursive DFS. It returns the
total minutes of any valid path, not necessarily the shortest.
It returns 0 when start == end, and None when no path exists.
A failed branch returns None; a successful path that totals 0
returns 0, so 0 and None must not be confused. The DFS must
terminate on cycles (visited set) and must not reuse a town
within one path.

Unknown towns: `is_reachable` and `travel_time` raise ValueError
for a town not in the network.

## The map

Towns: Alder, Birch, Cedar, Dahlia, Elm, Fern, Hill, Ivy.

Roads:

- Alder - Birch, 10 minutes
- Birch - Cedar, 15 minutes
- Cedar - Dahlia, 20 minutes
- Dahlia - Elm, 25 minutes
- Alder - Elm, 50 minutes
- Birch - Elm, 15 minutes
- Elm - Fern, 0 minutes
- Hill - Ivy, 12 minutes

Hill and Ivy form a separate component with no road to the main
network, so Alder cannot reach Hill.

The same map is drawn in `road_map.png`: towns are vertices, roads
are bidirectional edges, numbers are minutes. Hill and Ivy sit apart
in a dashed box.

![Road network graph](road_network_graph.png)

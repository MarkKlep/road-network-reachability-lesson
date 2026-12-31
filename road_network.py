"""Road network reachability.

Data is in-memory only after loading. Nothing persists between runs.
Standard library only. Python 3.11+.

BUG (starter only): build_network stores each road in one direction
only, from -> to. Roads are bidirectional in the real network, so
reachability in the reverse direction is missed. The fix is to add
the reverse connection for every road.
TODO FIXME HACK NOTE
"""


def load_roads(path):
    """Load a JSON list of road records from path."""
    import json

    with open(path, "r", encoding="utf-8") as handle:
        records = json.load(handle)
    return records


def build_network(records):
    """Build an adjacency dict {town: [(neighbor, minutes), ...]}.

    Starter version: each road is stored in one direction only.
    """
    network = {}
    for record in records:
        start = record["from"]
        end = record["to"]
        minutes = record["minutes"]
        network.setdefault(start, []).append((end, minutes))
        network.setdefault(end, []).append((start, minutes))
    return network


def _check_town(network, town):
    if town not in network:
        raise ValueError("unknown town: " + town)


def is_reachable(network, start, end):
    """Return True if end can be reached from start, else False.

    Raises ValueError for a town not in the network.
    """
    _check_town(network, start)
    _check_town(network, end)
    if start == end:
        return True
    seen = {start}
    stack = [start]
    while stack:
        town = stack.pop()
        for neighbor, _minutes in network.get(town, []):
            if neighbor == end:
                return True
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return False


def travel_time(network, start, end):
    """Return the total minutes of any valid path, or None.

    Follow-up, stubbed in the starter. To be implemented with a
    recursive DFS: return 0 when start == end, return None when no
    path exists, and use a visited set so the search terminates on
    cycles and never reuses a town within one path.

    Raises ValueError when either town is unknown.
    """
    _check_town(network, start)
    _check_town(network, end)
    queue = [(start, 0)]
    visited = set()
    while queue:
        current_town, current_time = queue.pop(0)
        if current_town == end:
            return current_time
        visited.add(current_town)
        for neighbor, minutes in network.get(current_town, []):
            if neighbor not in visited:
                queue.append((neighbor, current_time + minutes))
    return None

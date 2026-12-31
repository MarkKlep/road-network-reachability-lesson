"""Tests for the road network lesson.

Run: python3 -m unittest test_road_network

Valid simple-path totals, Alder to Elm (direct 50; Alder-Birch-Elm
25; Alder-Birch-Cedar-Dahlia-Elm 70): {25, 50, 70}. The same set
holds Elm to Alder, Fern to Alder, and Alder to Fern (Fern adds 0).
Valid totals, Alder to Cedar (Alder-Birch-Cedar 25;
Alder-Birch-Elm-Dahlia-Cedar 70; Alder-Elm-Birch-Cedar 80;
Alder-Elm-Dahlia-Cedar 95): {25, 70, 80, 95}. The same set holds
Cedar to Alder. The tests assert membership in those sets, never
the minimum, because the contract is any valid path, not the
shortest path. Note the solution DFS returns 70 for Alder to Elm:
it explores the Cedar-Dahlia branch first, so the returned path
is valid but not the shortest.
"""

import os
import unittest

from road_network import build_network, is_reachable, load_roads, travel_time

HERE = os.path.dirname(os.path.abspath(__file__))


def make_network():
    return build_network(load_roads(os.path.join(HERE, "roads.json")))


class TestRoadNetwork(unittest.TestCase):
    def test_load_roads_returns_records(self):
        records = load_roads(os.path.join(HERE, "roads.json"))
        self.assertEqual(len(records), 8)
        self.assertIn(
            {"from": "Alder", "to": "Birch", "minutes": 10}, records
        )
        self.assertIn({"from": "Elm", "to": "Fern", "minutes": 0}, records)

    def test_reachable_forward_chain(self):
        network = make_network()
        self.assertTrue(is_reachable(network, "Alder", "Cedar"))

    def test_reachable_reverse_chain(self):
        network = make_network()
        self.assertTrue(is_reachable(network, "Cedar", "Alder"))

    def test_reachable_transitive_reverse(self):
        network = make_network()
        self.assertTrue(is_reachable(network, "Fern", "Alder"))

    def test_unreachable_isolated_component(self):
        network = make_network()
        self.assertFalse(is_reachable(network, "Alder", "Hill"))
        self.assertFalse(is_reachable(network, "Hill", "Alder"))

    def test_unknown_town_raises(self):
        network = make_network()
        with self.assertRaises(ValueError):
            is_reachable(network, "Alder", "Nowhere")
        with self.assertRaises(ValueError):
            is_reachable(network, "Nowhere", "Alder")
        with self.assertRaises(ValueError):
            travel_time(network, "Alder", "Nowhere")

    def test_start_equals_end(self):
        network = make_network()
        self.assertTrue(is_reachable(network, "Alder", "Alder"))
        self.assertEqual(travel_time(network, "Alder", "Alder"), 0)

    def test_travel_time_forward_chain(self):
        network = make_network()
        self.assertIn(travel_time(network, "Alder", "Cedar"), {25, 70, 80, 95})

    def test_travel_time_reverse(self):
        network = make_network()
        self.assertIn(travel_time(network, "Fern", "Alder"), {25, 50, 70})

    def test_travel_time_two_paths_alder_to_elm(self):
        network = make_network()
        self.assertIn(travel_time(network, "Alder", "Elm"), {25, 50, 70})

    def test_travel_time_two_paths_elm_to_alder(self):
        network = make_network()
        self.assertIn(travel_time(network, "Elm", "Alder"), {25, 50, 70})

    def test_travel_time_zero_minute_road(self):
        network = make_network()
        result = travel_time(network, "Elm", "Fern")
        self.assertIsNotNone(result)
        self.assertEqual(result, 0)

    def test_travel_time_to_isolated_is_none(self):
        network = make_network()
        self.assertIsNone(travel_time(network, "Alder", "Hill"))

    def test_travel_time_cyclic_map_terminates(self):
        network = make_network()
        result = travel_time(network, "Alder", "Fern")
        self.assertIsNotNone(result)
        self.assertIn(result, {25, 50, 70})


if __name__ == "__main__":
    unittest.main()

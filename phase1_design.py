"""
=============================================================
PHASE 1 — Courier Problem Design and Planning (20 Marks)
=============================================================
Defines:
  - Parcel data structure (id, weight, value/priority, deadline)
  - Delivery point / graph format
  - Algorithm selection rationale
  - Sample dataset loader

Algorithms used across the full project:
  Phase 2 → Merge Sort (parcels by deadline) + 0/1 Knapsack DP
  Phase 3 → Dijkstra's Shortest Path + Nearest-Neighbour TSP
  Phase 4 → Runtime benchmarking with timeit / matplotlib charts
=============================================================
"""

import json
import os


# ─────────────────────────────────────────────
# Data Structures
# ─────────────────────────────────────────────

class Parcel:
    """Represents a single parcel to be delivered."""

    def __init__(self, parcel_id: str, weight: float,
                 value: int, deadline: int, destination: str):
        """
        parcel_id   : unique identifier  e.g. "P1"
        weight      : weight in kg
        value       : priority score (higher = more important)
        deadline    : delivery deadline in hours from now
        destination : delivery location name / node id
        """
        self.parcel_id   = parcel_id
        self.weight      = weight
        self.value       = value
        self.deadline    = deadline
        self.destination = destination

    def __repr__(self):
        return (f"Parcel({self.parcel_id}, {self.weight}kg, "
                f"value={self.value}, deadline={self.deadline}h, "
                f"to={self.destination})")


class DeliveryGraph:
    """
    Weighted undirected graph representing delivery locations.
    Internally stored as an adjacency list:
      { 'A': [('B', 4), ('C', 2)], 'B': [...], ... }
    """

    def __init__(self):
        self.graph: dict[str, list[tuple[str, float]]] = {}

    def add_location(self, name: str):
        """Add a delivery location (node) if not already present."""
        if name not in self.graph:
            self.graph[name] = []

    def add_road(self, u: str, v: str, distance: float):
        """Add a bidirectional road (edge) between two locations."""
        self.add_location(u)
        self.add_location(v)
        self.graph[u].append((v, distance))
        self.graph[v].append((u, distance))

    def nodes(self):
        return list(self.graph.keys())

    def neighbours(self, node: str):
        return self.graph.get(node, [])

    def __repr__(self):
        lines = ["DeliveryGraph:"]
        for node, edges in self.graph.items():
            lines.append(f"  {node} → {edges}")
        return "\n".join(lines)


# ─────────────────────────────────────────────
# Sample Dataset
# ─────────────────────────────────────────────

def load_sample_data():
    """
    Returns a tuple (parcels, graph, depot, capacity_kg).
    Uses a small hard-coded dataset so the project runs
    without any external files.
    """

    # 10 parcels with different weights, values, deadlines
    parcels = [
        Parcel("P1",  3.0, 60, 2,  "B"),
        Parcel("P2",  2.0, 40, 5,  "C"),
        Parcel("P3",  5.0, 90, 1,  "D"),
        Parcel("P4",  1.5, 30, 4,  "E"),
        Parcel("P5",  4.0, 70, 3,  "F"),
        Parcel("P6",  2.5, 50, 6,  "C"),
        Parcel("P7",  3.5, 80, 2,  "B"),
        Parcel("P8",  1.0, 20, 7,  "G"),
        Parcel("P9",  4.5, 95, 1,  "D"),
        Parcel("P10", 2.0, 45, 5,  "E"),
    ]

    # Delivery graph — 7 locations (A = depot)
    #
    #        A
    #      / | \
    #     B  C  D
    #    / \    |
    #   E   F   G
    #
    graph = DeliveryGraph()
    roads = [
        ("A", "B", 4), ("A", "C", 3), ("A", "D", 7),
        ("B", "E", 5), ("B", "F", 6), ("C", "D", 2),
        ("D", "G", 3), ("E", "G", 4), ("F", "G", 5),
        ("C", "F", 4), ("E", "F", 3),
    ]
    for u, v, d in roads:
        graph.add_road(u, v, d)

    depot       = "A"
    capacity_kg = 10.0   # van can carry max 10 kg per trip

    return parcels, graph, depot, capacity_kg


# ─────────────────────────────────────────────
# Entry point for quick verification
# ─────────────────────────────────────────────

if __name__ == "__main__":
    parcels, graph, depot, cap = load_sample_data()

    print("=" * 55)
    print("PHASE 1 — Problem Design")
    print("=" * 55)
    print(f"\nDepot         : {depot}")
    print(f"Van capacity  : {cap} kg")
    print(f"\nTotal parcels : {len(parcels)}")
    for p in parcels:
        print(f"  {p}")
    print(f"\n{graph}")
    print("\nAlgorithm Plan:")
    print("  Phase 2 → Merge Sort by deadline, then 0/1 Knapsack DP")
    print("  Phase 3 → Dijkstra's for shortest paths, NN-TSP for route")
    print("  Phase 4 → Runtime benchmarks with varying dataset sizes")

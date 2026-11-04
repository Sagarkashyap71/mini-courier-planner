"""
=============================================================
PHASE 3 — Route Maker and Graph Processing (20 Marks)
=============================================================
Tasks:
  1. Build the customer delivery graph (done in Phase 1 design)
  2. Dijkstra's Algorithm — find shortest path from depot to
     every delivery location
  3. Nearest-Neighbour TSP Approximation — build a complete
     delivery route that visits all selected parcels' destinations
     and returns to the depot

Time Complexities:
  Dijkstra (min-heap) → O((V + E) log V)
  Nearest-Neighbour   → O(V²)
=============================================================
"""

import heapq
from phase1_design import DeliveryGraph, Parcel, load_sample_data


# ─────────────────────────────────────────────
# 1. DIJKSTRA'S SHORTEST PATH
# ─────────────────────────────────────────────

def dijkstra(graph: DeliveryGraph,
             source: str) -> tuple[dict, dict]:
    """
    Single-source shortest paths from `source` to all other nodes.

    Uses a min-heap (priority queue) for efficiency.

    Args:
        graph  : DeliveryGraph instance
        source : starting node (the depot)

    Returns:
        dist   : dict  { node → shortest distance from source }
        prev   : dict  { node → previous node on shortest path }

    Time:  O((V + E) log V)
    Space: O(V)
    """

    INF  = float('inf')
    dist = {node: INF for node in graph.nodes()}
    prev = {node: None for node in graph.nodes()}

    dist[source] = 0
    # Min-heap entries: (distance, node)
    heap = [(0, source)]

    while heap:
        current_dist, u = heapq.heappop(heap)

        # Skip stale entries (we may have pushed duplicates)
        if current_dist > dist[u]:
            continue

        for v, weight in graph.neighbours(u):
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


def reconstruct_path(prev: dict, target: str) -> list[str]:
    """Walk backwards through the `prev` map to build the path."""
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path


# ─────────────────────────────────────────────
# 2. NEAREST-NEIGHBOUR TSP APPROXIMATION
# ─────────────────────────────────────────────

def nearest_neighbour_tsp(dist_matrix: dict[str, dict[str, float]],
                          stops: list[str],
                          depot: str) -> tuple[list[str], float]:
    """
    Greedy nearest-neighbour heuristic for the Travelling Salesman
    Problem.  Starts at the depot, always moves to the closest
    unvisited stop, then returns home.

    This gives an approximate (not always optimal) solution.

    Args:
        dist_matrix : dict of dicts — dist_matrix[u][v] = shortest distance
        stops       : list of destination nodes to visit
        depot       : starting and ending node

    Returns:
        route        : ordered list of nodes to visit (includes depot at start/end)
        total_length : total route distance

    Time: O(V²) where V = number of stops
    """

    unvisited    = set(stops)
    current      = depot
    route        = [depot]
    total_length = 0.0

    while unvisited:
        # Find the nearest unvisited stop from the current location
        nearest  = None
        min_dist = float('inf')

        for stop in unvisited:
            d = dist_matrix[current].get(stop, float('inf'))
            if d < min_dist:
                min_dist = d
                nearest  = stop

        if nearest is None:
            break   # Disconnected graph (should not happen with our data)

        route.append(nearest)
        total_length += min_dist
        unvisited.discard(nearest)
        current = nearest

    # Return to depot
    return_dist   = dist_matrix[current].get(depot, float('inf'))
    total_length += return_dist
    route.append(depot)

    return route, total_length


# ─────────────────────────────────────────────
# Helper: build full distance matrix via Dijkstra
# ─────────────────────────────────────────────

def build_distance_matrix(graph: DeliveryGraph) -> dict[str, dict[str, float]]:
    """
    Run Dijkstra from every node to populate a full distance matrix.
    """
    matrix = {}
    for node in graph.nodes():
        dist, _ = dijkstra(graph, node)
        matrix[node] = dist
    return matrix


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def run_phase3(selected_parcels: list[Parcel],
               graph: DeliveryGraph,
               depot: str,
               verbose=True):
    """
    1. Run Dijkstra from depot to find shortest paths.
    2. Run NN-TSP to build the delivery route for selected parcels.

    Returns:
        route          : ordered list of stops
        total_distance : total route length
        dist_matrix    : full pairwise distance matrix
    """

    # Build distance matrix for all pairs
    dist_matrix = build_distance_matrix(graph)

    # Dijkstra output from depot
    dist_from_depot, prev_from_depot = dijkstra(graph, depot)

    if verbose:
        print("=" * 55)
        print("PHASE 3 — Route Maker and Graph Processing")
        print("=" * 55)
        print(f"\n[Dijkstra] Shortest distances from depot '{depot}':")
        for node in sorted(dist_from_depot):
            if node == depot:
                continue
            path = reconstruct_path(prev_from_depot, node)
            print(f"  {depot} → {node}  :  "
                  f"{dist_from_depot[node]:.1f} km   path: {' → '.join(path)}")

    # Collect unique destinations from selected parcels
    destinations = list(dict.fromkeys(p.destination for p in selected_parcels))

    # Run Nearest-Neighbour TSP
    route, total_distance = nearest_neighbour_tsp(dist_matrix, destinations, depot)

    if verbose:
        print(f"\n[NN-TSP] Delivery route for {len(destinations)} "
              f"unique destinations:")
        print(f"  Stops to visit : {destinations}")
        print(f"  Optimal route  : {' → '.join(route)}")
        print(f"  Total distance : {total_distance:.1f} km")

        # Show which parcels go to which stop
        print(f"\n  Parcel-to-stop mapping:")
        for stop in destinations:
            pkgs = [p.parcel_id for p in selected_parcels if p.destination == stop]
            print(f"    {stop}: {', '.join(pkgs)}")

    return route, total_distance, dist_matrix


if __name__ == "__main__":
    parcels, graph, depot, capacity = load_sample_data()

    # Phase 2 needed for selected parcels
    from phase2_sorting_knapsack import run_phase2
    _, selected, _ = run_phase2(parcels, capacity, verbose=False)

    run_phase3(selected, graph, depot)

"""
=============================================================
PHASE 4 — Performance Testing and Optimization (20 Marks)
=============================================================
Tasks:
  1. Run all algorithms on small and large datasets
  2. Measure and record runtime of each major step
  3. Generate a runtime comparison bar chart (saved as PNG)
  4. Suggest optimizations for future improvement

Time Complexity Summary:
  Merge Sort     → O(n log n)
  Knapsack DP    → O(n × W)
  Dijkstra       → O((V + E) log V)
  Nearest-Nbr TSP→ O(V²)
=============================================================
"""

import timeit
import random
import os

# Try importing matplotlib; if unavailable, skip chart generation
try:
    import matplotlib
    matplotlib.use('Agg')          # non-interactive backend (safe in all envs)
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    print("[Warning] matplotlib not found — chart will be skipped.")

from phase1_design  import Parcel, DeliveryGraph
from phase2_sorting_knapsack import merge_sort, knapsack_01
from phase3_graph_routing    import build_distance_matrix, nearest_neighbour_tsp


# ─────────────────────────────────────────────
# Dataset generators
# ─────────────────────────────────────────────

LOCATIONS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]

def generate_parcels(n: int) -> list[Parcel]:
    """Generate n random parcels."""
    random.seed(42)
    return [
        Parcel(
            parcel_id   = f"P{i+1}",
            weight      = round(random.uniform(0.5, 10.0), 1),
            value       = random.randint(10, 100),
            deadline    = random.randint(1, 10),
            destination = random.choice(LOCATIONS[1:])   # exclude depot A
        )
        for i in range(n)
    ]


def generate_graph(n_nodes: int) -> DeliveryGraph:
    """Generate a random connected graph with n_nodes locations."""
    random.seed(42)
    nodes = [chr(65 + i) for i in range(min(n_nodes, 26))]
    g = DeliveryGraph()

    # Ensure connectivity: chain all nodes first
    for i in range(len(nodes) - 1):
        g.add_road(nodes[i], nodes[i + 1], random.randint(1, 10))

    # Add extra random edges for richness
    for _ in range(n_nodes):
        u, v = random.sample(nodes, 2)
        if u != v:
            g.add_road(u, v, random.randint(1, 15))

    return g


# ─────────────────────────────────────────────
# Timing helper
# ─────────────────────────────────────────────

def time_it(func, *args, repeats=5) -> float:
    """Return average elapsed time in milliseconds over `repeats` runs."""
    total = timeit.timeit(lambda: func(*args), number=repeats)
    return (total / repeats) * 1000   # convert seconds → ms


# ─────────────────────────────────────────────
# Main benchmark
# ─────────────────────────────────────────────

def run_phase4(output_dir: str = "."):
    """
    Benchmark all four algorithm stages across increasing dataset sizes
    and produce a grouped bar chart.
    """

    sizes     = [10, 50, 100, 200, 500]
    capacity  = 50.0

    # Collect runtimes: each key maps to a list (one per size)
    runtimes = {
        "Merge Sort"     : [],
        "Knapsack DP"    : [],
        "Dijkstra"       : [],
        "NN-TSP"         : [],
    }

    print("=" * 55)
    print("PHASE 4 — Performance Testing")
    print("=" * 55)
    print(f"\n{'Size':>6}  {'Merge Sort':>12}  {'Knapsack DP':>12}  "
          f"{'Dijkstra':>10}  {'NN-TSP':>8}")
    print("-" * 60)

    for n in sizes:
        parcels = generate_parcels(n)
        n_nodes = min(n // 5 + 5, 20)   # scale graph with dataset
        graph   = generate_graph(n_nodes)
        depot   = chr(65)                # 'A'

        # Limit destinations to nodes that exist in graph
        graph_nodes = set(graph.nodes())
        for p in parcels:
            if p.destination not in graph_nodes:
                p.destination = random.choice(list(graph_nodes - {depot}))

        # 1. Merge Sort
        t_sort = time_it(merge_sort, parcels)

        # 2. Knapsack DP  (run on sorted parcels)
        sorted_p = merge_sort(parcels)
        t_knap   = time_it(knapsack_01, sorted_p, capacity)

        # 3. Dijkstra (build full distance matrix)
        t_dijk = time_it(build_distance_matrix, graph)

        # 4. NN-TSP
        dist_mat     = build_distance_matrix(graph)
        selected_p, _= knapsack_01(sorted_p, capacity)
        stops        = list(dict.fromkeys(p.destination for p in selected_p))
        if not stops:
            stops = [list(graph_nodes - {depot})[0]]
        t_tsp = time_it(nearest_neighbour_tsp, dist_mat, stops, depot)

        # Store
        runtimes["Merge Sort"].append(t_sort)
        runtimes["Knapsack DP"].append(t_knap)
        runtimes["Dijkstra"].append(t_dijk)
        runtimes["NN-TSP"].append(t_tsp)

        print(f"{n:>6}  "
              f"{t_sort:>10.3f}ms  {t_knap:>10.3f}ms  "
              f"{t_dijk:>8.3f}ms  {t_tsp:>6.3f}ms")

    # ─── Chart ─────────────────────────────────
    if HAS_MATPLOTLIB:
        _plot_chart(sizes, runtimes, output_dir)
        print(f"\n[Chart] Saved to '{output_dir}/runtime_chart.png'")
    else:
        print("\n[Chart] Skipped (matplotlib not installed).")

    # ─── Optimization suggestions ───────────────
    _print_optimizations()

    return sizes, runtimes


def _plot_chart(sizes, runtimes, output_dir):
    """Save a grouped bar chart of runtimes vs dataset size."""
    labels  = [str(s) for s in sizes]
    algo_names = list(runtimes.keys())
    n_algos = len(algo_names)
    n_sizes = len(sizes)

    x     = range(n_sizes)
    width = 0.18

    fig, ax = plt.subplots(figsize=(11, 6))

    for i, algo in enumerate(algo_names):
        offset = (i - n_algos / 2 + 0.5) * width
        bars   = ax.bar([xi + offset for xi in x],
                        runtimes[algo], width,
                        label=algo)
        # Add value labels on bars
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2,
                    h + 0.01, f"{h:.2f}",
                    ha='center', va='bottom', fontsize=7)

    ax.set_xlabel("Number of Parcels / Dataset Size", fontsize=12)
    ax.set_ylabel("Average Runtime (ms)", fontsize=12)
    ax.set_title("Mini-Courier Planner — Algorithm Runtime Comparison",
                 fontsize=13, fontweight='bold')
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    chart_path = os.path.join(output_dir, "runtime_chart.png")
    plt.savefig(chart_path, dpi=150)
    plt.close()


def _print_optimizations():
    """Print future optimization suggestions."""
    print("\n" + "=" * 55)
    print("Optimization Suggestions")
    print("=" * 55)

    suggestions = [
        ("Merge Sort → Timsort",
         "Python's built-in sorted() uses Timsort, which is faster "
         "in practice for partially sorted data (O(n) best case)."),
        ("Knapsack → Branch & Bound",
         "For large n, Branch & Bound prunes the search space and "
         "can outperform DP when many items are too heavy."),
        ("Dijkstra → A* with heuristic",
         "If geographic coordinates are available, A* uses a "
         "distance heuristic to explore fewer nodes."),
        ("NN-TSP → 2-opt Improvement",
         "After building the NN route, 2-opt repeatedly reverses "
         "sub-sequences to reduce crossing edges, improving route quality."),
        ("Parallelism",
         "Dijkstra from different source nodes can be run in parallel "
         "using Python's multiprocessing for large graphs."),
    ]

    for title, desc in suggestions:
        print(f"\n  ▸ {title}")
        print(f"    {desc}")


if __name__ == "__main__":
    run_phase4(output_dir=".")

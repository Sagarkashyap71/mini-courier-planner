"""
=============================================================
  Mini-Courier Planner — Capstone Assignment
  Course  : Design & Analysis of Algorithms (ETCCDA302)
  Student : Sagar Kashyap
  GitHub  : github.com/SagarKashyap71
=============================================================

Run this file to execute all five phases in order:
  python main.py

Requirements:
  pip install matplotlib          (for the runtime chart)
  No other external libraries needed.
=============================================================
"""

from phase1_design           import load_sample_data
from phase2_sorting_knapsack import run_phase2
from phase3_graph_routing    import run_phase3
from phase4_performance      import run_phase4

DIVIDER = "\n" + "=" * 55 + "\n"


def main():
    print(DIVIDER)
    print("  Mini-Courier Planner — Full System Run")
    print(DIVIDER)

    # ── PHASE 1: Load data ──────────────────────────────────
    parcels, graph, depot, capacity = load_sample_data()

    print("PHASE 1 — Problem Design Summary")
    print(f"  Depot           : {depot}")
    print(f"  Van capacity    : {capacity} kg")
    print(f"  Total parcels   : {len(parcels)}")
    print(f"  Delivery nodes  : {', '.join(sorted(graph.nodes()))}")
    print(f"  Algorithms plan :")
    print(f"    Phase 2 → Merge Sort + 0/1 Knapsack DP")
    print(f"    Phase 3 → Dijkstra's + Nearest-Neighbour TSP")
    print(f"    Phase 4 → Runtime benchmarks with charts")

    # ── PHASE 2: Sort + Knapsack ───────────────────────────
    print(DIVIDER)
    sorted_parcels, selected_parcels, total_value = run_phase2(
        parcels, capacity, verbose=True
    )

    # ── PHASE 3: Routing ────────────────────────────────────
    print(DIVIDER)
    route, total_distance, dist_matrix = run_phase3(
        selected_parcels, graph, depot, verbose=True
    )

    # ── PHASE 4: Performance Testing ────────────────────────
    print(DIVIDER)
    run_phase4(output_dir=".")

    # ── Summary ─────────────────────────────────────────────
    print(DIVIDER)
    print("FINAL SUMMARY")
    print("=" * 55)
    print(f"  Parcels loaded   : {len(selected_parcels)} / {len(parcels)}")
    print(f"  Total value      : {total_value}")
    print(f"  Total weight     : "
          f"{sum(p.weight for p in selected_parcels):.1f} kg / {capacity} kg")
    print(f"  Delivery route   : {' → '.join(route)}")
    print(f"  Route distance   : {total_distance:.1f} km")
    print("\nAll phases completed successfully!")
    print("See 'runtime_chart.png' for the performance chart.")
    print("=" * 55)


if __name__ == "__main__":
    main()

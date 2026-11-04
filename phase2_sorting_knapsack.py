"""
=============================================================
PHASE 2 — Package Prioritization and Box Filling (20 Marks)
=============================================================
Tasks:
  1. Sort parcels by delivery deadline (ascending) using Merge Sort
     → Earlier deadlines = higher priority
  2. Apply 0/1 Knapsack Dynamic Programming to select the best
     subset of parcels that fits within the van's weight capacity
     while maximizing total value/priority.

Time Complexities:
  Merge Sort  → O(n log n)
  0/1 Knapsack DP → O(n × W)   where W = capacity × 10 (integer scaling)
=============================================================
"""

from phase1_design import Parcel, load_sample_data


# ─────────────────────────────────────────────
# 1. MERGE SORT — sort by deadline (ascending)
# ─────────────────────────────────────────────

def merge_sort(parcels: list[Parcel]) -> list[Parcel]:
    """
    Recursively splits the list in half, sorts each half,
    then merges them back in deadline order (earliest first).

    Time:  O(n log n)
    Space: O(n)  — extra arrays during merging
    """
    if len(parcels) <= 1:
        return parcels

    mid   = len(parcels) // 2
    left  = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])
    return _merge(left, right)


def _merge(left: list[Parcel], right: list[Parcel]) -> list[Parcel]:
    """Merge two sorted sublists into one sorted list."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        # Earlier deadline comes first; ties broken by higher value
        if (left[i].deadline < right[j].deadline or
                (left[i].deadline == right[j].deadline and
                 left[i].value > right[j].value)):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ─────────────────────────────────────────────
# 2. 0/1 KNAPSACK DP — optimal parcel selection
# ─────────────────────────────────────────────

WEIGHT_SCALE = 10   # multiply kg by 10 to work with integers

def knapsack_01(parcels: list[Parcel],
                capacity_kg: float) -> tuple[list[Parcel], int]:
    """
    Classic 0/1 Knapsack via bottom-up Dynamic Programming.

    Each parcel can be included (1) or excluded (0) — it cannot
    be split.  We maximize total 'value' subject to total weight
    ≤ capacity_kg.

    Args:
        parcels     : list of Parcel objects (pre-sorted is fine)
        capacity_kg : maximum weight the van can carry

    Returns:
        (selected_parcels, total_value)

    Time:  O(n × W)   where W = capacity × WEIGHT_SCALE
    Space: O(n × W)   for the DP table
    """

    # Convert weights to integers (multiply by WEIGHT_SCALE)
    n  = len(parcels)
    W  = int(capacity_kg * WEIGHT_SCALE)

    weights = [int(p.weight * WEIGHT_SCALE) for p in parcels]
    values  = [p.value for p in parcels]

    # Build DP table: dp[i][w] = max value using first i items, weight ≤ w
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            # Option A: skip parcel i
            dp[i][w] = dp[i - 1][w]

            # Option B: include parcel i (only if it fits)
            if weights[i - 1] <= w:
                include = dp[i - 1][w - weights[i - 1]] + values[i - 1]
                if include > dp[i][w]:
                    dp[i][w] = include

    # Back-track through DP table to find which parcels were selected
    selected = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:   # parcel i was included
            selected.append(parcels[i - 1])
            w -= weights[i - 1]

    selected.reverse()   # restore original order
    total_value = dp[n][W]
    return selected, total_value


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def run_phase2(parcels, capacity_kg, verbose=True):
    """Run sorting and knapsack; return sorted list and selected parcels."""

    # --- Step 1: Sort by deadline ---
    sorted_parcels = merge_sort(parcels)

    if verbose:
        print("=" * 55)
        print("PHASE 2 — Package Prioritization & Box Filling")
        print("=" * 55)
        print(f"\n[Merge Sort] Parcels sorted by deadline (earliest first):")
        print(f"  {'ID':<6} {'Weight':>7} {'Value':>6} {'Deadline':>9} {'Destination':>12}")
        print("  " + "-" * 46)
        for p in sorted_parcels:
            print(f"  {p.parcel_id:<6} {p.weight:>6.1f}kg "
                  f"{p.value:>6}  {p.deadline:>7}h  {p.destination:>12}")

    # --- Step 2: Knapsack DP ---
    selected, total_value = knapsack_01(sorted_parcels, capacity_kg)
    total_weight = sum(p.weight for p in selected)

    if verbose:
        print(f"\n[0/1 Knapsack DP] Van capacity: {capacity_kg} kg")
        print(f"  {'ID':<6} {'Weight':>7} {'Value':>6} {'Destination':>12}")
        print("  " + "-" * 36)
        for p in selected:
            print(f"  {p.parcel_id:<6} {p.weight:>6.1f}kg "
                  f"{p.value:>6}  {p.destination:>12}")
        print(f"\n  Total weight : {total_weight:.1f} kg / {capacity_kg} kg")
        print(f"  Total value  : {total_value}")
        print(f"  Parcels loaded: {len(selected)} / {len(parcels)}")

    return sorted_parcels, selected, total_value


if __name__ == "__main__":
    parcels, graph, depot, capacity = load_sample_data()
    run_phase2(parcels, capacity)

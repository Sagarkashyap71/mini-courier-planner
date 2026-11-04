# Mini-Courier Planner
**Capstone Assignment — Design & Analysis of Algorithms (ETCCDA302)**  
**K.R. Mangalam University, Gurugram**  
**Student:** Sagar Kashyap | **GitHub:** [SagarKashyap71](https://github.com/SagarKashyap71)

---

## Problem Statement
Build a prototype that, given a list of parcels and delivery points, generates an **ordered delivery route** and an **optimized packing plan** by integrating:
- Sorting algorithms
- Dynamic programming (Knapsack)
- Graph shortest-path algorithms (Dijkstra)
- Approximation algorithms (Nearest-Neighbour TSP)

---

## Project Structure

```
mini_courier_planner/
├── main.py                    ← Run this to execute all phases
├── phase1_design.py           ← Data structures, graph, sample data
├── phase2_sorting_knapsack.py ← Merge Sort + 0/1 Knapsack DP
├── phase3_graph_routing.py    ← Dijkstra + Nearest-Neighbour TSP
├── phase4_performance.py      ← Runtime benchmarks + chart
├── runtime_chart.png          ← Generated after running main.py
└── README.md                  ← This file
```

---

## How to Run

### 1. Install dependencies
```bash
pip install matplotlib
```

### 2. Run all phases
```bash
python main.py
```

### 3. Run individual phases
```bash
python phase1_design.py
python phase2_sorting_knapsack.py
python phase3_graph_routing.py
python phase4_performance.py
```

---

## Phase-wise Description

### Phase 1 — Problem Design (20 marks)
- Defined `Parcel` class with attributes: `id, weight, value, deadline, destination`
- Defined `DeliveryGraph` as a weighted undirected adjacency list
- Sample dataset: 10 parcels, 7 delivery locations (A–G), depot at A
- Algorithm plan documented with complexity rationale

### Phase 2 — Package Prioritization & Box Filling (20 marks)
| Algorithm | Purpose | Complexity |
|-----------|---------|------------|
| **Merge Sort** | Sort parcels by delivery deadline (ascending) | O(n log n) |
| **0/1 Knapsack DP** | Select best subset of parcels within weight capacity | O(n × W) |

- Weights scaled ×10 to work with integers in the DP table
- Back-tracking used to identify which parcels were selected

### Phase 3 — Route Maker and Graph Processing (20 marks)
| Algorithm | Purpose | Complexity |
|-----------|---------|------------|
| **Dijkstra's** | Shortest path from depot to all delivery points | O((V+E) log V) |
| **Nearest-Neighbour TSP** | Approximate optimal delivery route | O(V²) |

- Full distance matrix built by running Dijkstra from every node
- TSP approximation: always travel to the closest unvisited stop

### Phase 4 — Performance Testing (20 marks)
- Benchmarked on dataset sizes: 10, 50, 100, 200, 500 parcels
- Runtimes measured using Python's `timeit` (5 repetitions, averaged)
- Results displayed in a grouped bar chart (`runtime_chart.png`)
- Optimization suggestions provided for each algorithm

### Phase 5 — Final Report and Demonstration (20 marks)
- This README serves as the documentation
- Run `main.py` for a complete output trace (screenshots evidence)
- Full source code with inline comments uploaded to GitHub

---

## Sample Output

```
PHASE 2 — Package Prioritization & Box Filling
[Merge Sort] Parcels sorted by deadline (earliest first):
  ID     Weight  Value  Deadline  Destination
  P3      5.0kg     90        1h            D
  P9      4.5kg     95        1h            D
  P1      3.0kg     60        2h            B
  ...

[0/1 Knapsack DP] Van capacity: 10.0 kg
  P9      4.5kg     95            D
  P5      4.0kg     70            F
  P1      3.0kg     60            B   ← only if fits
  Total weight : 9.5 kg / 10.0 kg
  Total value  : 165

PHASE 3 — Route Maker and Graph Processing
[Dijkstra] Shortest distances from depot 'A':
  A → B  : 4.0 km   path: A → B
  A → C  : 3.0 km   path: A → C
  A → D  : 5.0 km   path: A → C → D
  ...

[NN-TSP] Delivery route:
  Optimal route  : A → D → F → B → A
  Total distance : 18.0 km
```

---

## Algorithm Complexity Summary

| Algorithm | Time | Space |
|-----------|------|-------|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack DP | O(n × W) | O(n × W) |
| Dijkstra (min-heap) | O((V+E) log V) | O(V) |
| Nearest-Neighbour TSP | O(V²) | O(V) |

---

## Optimization Suggestions (Phase 4)

| Current | Improvement | Benefit |
|---------|-------------|---------|
| Merge Sort | Python `sorted()` (Timsort) | Faster on partially sorted data |
| 0/1 Knapsack DP | Branch & Bound | Better for large n with heavy items |
| Dijkstra | A* with geographic heuristic | Explores fewer nodes |
| NN-TSP | 2-opt post-processing | Removes crossing edges in route |
| Dijkstra (single) | Parallel Dijkstra | Faster full distance matrix |

"""
campus_algorithm_demo.py
━━━━━━━━━━━━━━━━━━━━━━━━
Standalone CLI demo of the Hamiltonian Cycle backtracking algorithm.
Run this if you don't have Flask available.

Usage:
    python campus_algorithm_demo.py
"""

import time


# ─────────────────────────────────────────────────────────
#  LOCATIONS
# ─────────────────────────────────────────────────────────
LOCATIONS = [
    (0,  "Main Gate",      "🏛️"),
    (1,  "Admin Block",    "🏢"),
    (2,  "Library",        "📚"),
    (3,  "CS Department",  "💻"),
    (4,  "Cafeteria",      "🍽️"),
    (5,  "Sports Complex", "⚽"),
    (6,  "Hostel Block",   "🏠"),
    (7,  "Auditorium",     "🎭"),
    (8,  "Medical Centre", "🏥"),
    (9,  "Parking Lot",    "🅿️"),
]

# Adjacency matrix
GRAPH = [
    [0, 1, 1, 0, 1, 0, 0, 0, 0, 0],  # Main Gate
    [1, 0, 0, 1, 1, 0, 0, 0, 0, 0],  # Admin Block
    [1, 0, 0, 0, 1, 1, 0, 0, 0, 0],  # Library
    [0, 1, 0, 0, 1, 0, 1, 0, 0, 0],  # CS Department
    [1, 1, 1, 1, 0, 1, 0, 0, 1, 0],  # Cafeteria
    [0, 0, 1, 0, 1, 0, 0, 1, 0, 0],  # Sports Complex
    [0, 0, 0, 1, 0, 0, 0, 0, 1, 1],  # Hostel Block
    [0, 0, 0, 0, 0, 1, 0, 0, 1, 1],  # Auditorium
    [0, 0, 0, 0, 1, 0, 1, 1, 0, 1],  # Medical Centre
    [0, 0, 0, 0, 0, 0, 1, 1, 1, 0],  # Parking Lot
]

N = len(LOCATIONS)
NAMES = [loc[1] for loc in LOCATIONS]
ICONS = [loc[2] for loc in LOCATIONS]


# ─────────────────────────────────────────────────────────
#  HAMILTONIAN CYCLE — BACKTRACKING
# ─────────────────────────────────────────────────────────

calls = 0
path  = []

def is_safe(vertex, pos):
    """
    Check whether 'vertex' can be placed at position 'pos' in the path.
    Conditions:
      1. There must be a direct edge from the previous vertex.
      2. Vertex must not already be in the path.
    """
    if GRAPH[path[pos - 1]][vertex] == 0:
        return False
    if vertex in path:
        return False
    return True


def solve_util(pos):
    global calls
    calls += 1

    # Base case: all vertices included in path
    if pos == N:
        # Check if last vertex can return to the start vertex
        if GRAPH[path[pos - 1]][path[0]] == 1:
            return True
        return False

    # Try different vertices as the next candidate
    for vertex in range(N):
        if is_safe(vertex, pos):
            path.append(vertex)
            print(f"  {'  ' * (pos-1)}→ Step {pos}: Visiting [{ICONS[vertex]}] {NAMES[vertex]}")

            if solve_util(pos + 1):
                return True

            # Backtrack
            removed = path.pop()
            print(f"  {'  ' * (pos-1)}← Backtrack from [{ICONS[removed]}] {NAMES[removed]}")

    return False


def hamiltonian_cycle():
    global path, calls
    path  = [0]   # start from vertex 0
    calls = 0

    print("\n" + "═" * 60)
    print("  🎓 CAMPUS TOUR PLANNER — HAMILTONIAN CYCLE ALGORITHM")
    print("═" * 60)
    print(f"\n  Campus: {N} locations, solving via Backtracking\n")
    print(f"  ▶ Start: [{ICONS[0]}] {NAMES[0]}\n")
    print("  [ Backtracking Trace ]\n")

    start = time.perf_counter()
    found = solve_util(1)
    elapsed = (time.perf_counter() - start) * 1000

    print()
    print("─" * 60)
    if found:
        cycle = path + [path[0]]
        print("\n  ✅ HAMILTONIAN CYCLE FOUND!\n")
        print("  📍 Campus Tour Route:")
        print()
        for i, v in enumerate(cycle):
            if i < len(cycle) - 1:
                print(f"    {i+1:2d}. [{ICONS[v]}] {NAMES[v]}")
            else:
                print(f"       ↩  [{ICONS[v]}] {NAMES[v]} (Back to Start)")
    else:
        print("\n  ❌ NO HAMILTONIAN CYCLE EXISTS")
        print("  The current campus layout has no complete tour route.")

    print()
    print("  📊 Algorithm Statistics:")
    print(f"     • Nodes (Locations)  : {N}")
    print(f"     • Backtrack Calls    : {calls}")
    print(f"     • Execution Time     : {elapsed:.4f} ms")
    print(f"     • Time Complexity    : O(N!)  → {N}! = {factorial(N):,}")
    print(f"     • Space Complexity   : O(N)")
    print(f"     • Problem Class      : NP-Complete")
    print("═" * 60)


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    hamiltonian_cycle()

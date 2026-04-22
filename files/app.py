from flask import Flask, render_template, request, jsonify
import time
import json

app = Flask(__name__)

# ─────────────────────────────────────────────
#  Hamiltonian Cycle Algorithm (Backtracking)
# ─────────────────────────────────────────────

class HamiltonianCycleSolver:
    def __init__(self, graph, node_names):
        self.graph = graph          # adjacency matrix
        self.n = len(graph)
        self.node_names = node_names
        self.path = []
        self.steps = []             # for step-by-step trace
        self.calls = 0              # backtracking calls counter

    def is_safe(self, vertex, pos):
        """Check if vertex can be added at position pos in the path."""
        # Must be adjacent to the previous vertex
        if self.graph[self.path[pos - 1]][vertex] == 0:
            return False
        # Must not already be in the path
        if vertex in self.path:
            return False
        return True

    def solve_util(self, pos):
        self.calls += 1

        # Base case: all vertices included
        if pos == self.n:
            # Check if last vertex connects back to start
            if self.graph[self.path[pos - 1]][self.path[0]] == 1:
                self.steps.append({
                    "type": "success",
                    "path": self.path[:],
                    "message": f"✓ Hamiltonian Cycle found! Last stop connects back to start."
                })
                return True
            else:
                self.steps.append({
                    "type": "backtrack",
                    "path": self.path[:],
                    "message": f"✗ No return edge to start. Backtracking..."
                })
                return False

        for vertex in range(self.n):
            if self.is_safe(vertex, pos):
                self.path.append(vertex)
                self.steps.append({
                    "type": "explore",
                    "path": self.path[:],
                    "vertex": vertex,
                    "message": f"→ Visiting: {self.node_names[vertex]} (step {pos + 1}/{self.n})"
                })

                if self.solve_util(pos + 1):
                    return True

                # Backtrack
                removed = self.path.pop()
                self.steps.append({
                    "type": "backtrack",
                    "path": self.path[:],
                    "vertex": removed,
                    "message": f"← Backtrack from: {self.node_names[removed]}"
                })

        return False

    def solve(self):
        start_time = time.perf_counter()
        self.path = [0]             # Always start from vertex 0
        self.steps = []
        self.calls = 0

        self.steps.append({
            "type": "start",
            "path": [0],
            "message": f"▶ Starting tour from: {self.node_names[0]}"
        })

        found = self.solve_util(1)
        elapsed = (time.perf_counter() - start_time) * 1000  # ms

        if found:
            cycle = self.path + [self.path[0]]  # complete cycle
            return {
                "found": True,
                "path": self.path,
                "cycle": cycle,
                "cycle_names": [self.node_names[i] for i in cycle],
                "steps": self.steps,
                "backtrack_calls": self.calls,
                "time_ms": round(elapsed, 4),
                "edges": self._path_edges(cycle)
            }
        else:
            return {
                "found": False,
                "path": [],
                "cycle": [],
                "cycle_names": [],
                "steps": self.steps,
                "backtrack_calls": self.calls,
                "time_ms": round(elapsed, 4),
                "edges": []
            }

    def _path_edges(self, cycle):
        edges = []
        for i in range(len(cycle) - 1):
            edges.append((cycle[i], cycle[i + 1]))
        return edges


# ─────────────────────────────────────────────
#  Default Campus Data
# ─────────────────────────────────────────────

DEFAULT_LOCATIONS = [
    {"id": 0, "name": "Main Gate",         "icon": "🏛️", "x": 400, "y": 80,  "desc": "Main entrance & security"},
    {"id": 1, "name": "Admin Block",       "icon": "🏢", "x": 220, "y": 200, "desc": "Administration & offices"},
    {"id": 2, "name": "Library",           "icon": "📚", "x": 580, "y": 200, "desc": "Central knowledge hub"},
    {"id": 3, "name": "CS Department",     "icon": "💻", "x": 120, "y": 360, "desc": "Computer Science labs"},
    {"id": 4, "name": "Cafeteria",         "icon": "🍽️", "x": 400, "y": 300, "desc": "Food court & dining"},
    {"id": 5, "name": "Sports Complex",    "icon": "⚽", "x": 680, "y": 360, "desc": "Gymnasium & grounds"},
    {"id": 6, "name": "Hostel Block",      "icon": "🏠", "x": 160, "y": 500, "desc": "Student residences"},
    {"id": 7, "name": "Auditorium",        "icon": "🎭", "x": 640, "y": 500, "desc": "Events & seminars"},
    {"id": 8, "name": "Medical Centre",    "icon": "🏥", "x": 400, "y": 460, "desc": "Health & wellness"},
    {"id": 9, "name": "Parking Lot",       "icon": "🅿️", "x": 400, "y": 580, "desc": "Vehicle parking"},
]

# Adjacency matrix (symmetric) — 1 = path exists between locations
DEFAULT_GRAPH = [
    # 0  1  2  3  4  5  6  7  8  9
    [0, 1, 1, 0, 1, 0, 0, 0, 0, 0],  # 0 Main Gate
    [1, 0, 0, 1, 1, 0, 0, 0, 0, 0],  # 1 Admin Block
    [1, 0, 0, 0, 1, 1, 0, 0, 0, 0],  # 2 Library
    [0, 1, 0, 0, 1, 0, 1, 0, 0, 0],  # 3 CS Department
    [1, 1, 1, 1, 0, 1, 0, 0, 1, 0],  # 4 Cafeteria
    [0, 0, 1, 0, 1, 0, 0, 1, 0, 0],  # 5 Sports Complex
    [0, 0, 0, 1, 0, 0, 0, 0, 1, 1],  # 6 Hostel Block
    [0, 0, 0, 0, 0, 1, 0, 0, 1, 1],  # 7 Auditorium
    [0, 0, 0, 0, 1, 0, 1, 1, 0, 1],  # 8 Medical Centre
    [0, 0, 0, 0, 0, 0, 1, 1, 1, 0],  # 9 Parking Lot
]


# ─────────────────────────────────────────────
#  Routes
# ─────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html",
                           locations=DEFAULT_LOCATIONS,
                           graph=DEFAULT_GRAPH)

@app.route("/solve", methods=["POST"])
def solve():
    data = request.get_json()
    graph = data.get("graph", DEFAULT_GRAPH)
    locations = data.get("locations", DEFAULT_LOCATIONS)
    names = [loc["name"] for loc in locations]

    solver = HamiltonianCycleSolver(graph, names)
    result = solver.solve()
    return jsonify(result)

@app.route("/reset", methods=["GET"])
def reset():
    return jsonify({
        "locations": DEFAULT_LOCATIONS,
        "graph": DEFAULT_GRAPH
    })

@app.route("/presets/<name>", methods=["GET"])
def get_preset(name):
    presets = {
        "easy": {
            "locations": DEFAULT_LOCATIONS[:5],
            "graph": [
                [0, 1, 1, 0, 1],
                [1, 0, 1, 1, 0],
                [1, 1, 0, 1, 1],
                [0, 1, 1, 0, 1],
                [1, 0, 1, 1, 0],
            ]
        },
        "no_solution": {
            "locations": DEFAULT_LOCATIONS[:5],
            "graph": [
                [0, 1, 0, 0, 0],
                [1, 0, 1, 0, 0],
                [0, 1, 0, 1, 0],
                [0, 0, 1, 0, 0],
                [0, 0, 0, 0, 0],
            ]
        },
        "full": {
            "locations": DEFAULT_LOCATIONS,
            "graph": DEFAULT_GRAPH
        }
    }
    preset = presets.get(name, presets["full"])
    return jsonify(preset)

if __name__ == "__main__":
    app.run(debug=True, port=5000)

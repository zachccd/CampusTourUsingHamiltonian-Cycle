# 🎓 Campus Tour Planner — Hamiltonian Cycle Algorithm
### Design & Analysis of Algorithms (DAA) Project

---

## 📌 Project Overview

A **real-world application** of the **Hamiltonian Cycle Problem** that helps a campus visitor plan an efficient tour — visiting every important location **exactly once** and returning to the starting point.

The system provides:
- 🗺️ **Interactive campus graph** with visual node/edge animations
- 🔁 **Step-by-step backtracking trace** with colour-coded exploration
- ✏️ **Editable adjacency matrix** — toggle paths between locations
- 📊 **Real-time algorithm statistics** (calls, time, steps)
- 🎲 **Randomize & reset** campus layouts

---

## 🧠 Algorithm Details

| Property         | Detail                                |
|-----------------|---------------------------------------|
| **Algorithm**   | Backtracking (Depth-First Search)     |
| **Problem**     | Hamiltonian Cycle                     |
| **Class**       | NP-Complete                           |
| **Time**        | O(N!)                                 |
| **Space**       | O(N)                                  |
| **Start Node**  | Always vertex 0 (Main Gate)           |

### How Backtracking Works

1. Start at **Main Gate** (vertex 0)
2. At each step, try all adjacent unvisited nodes
3. If a node is safe (adjacent + unvisited), add it to the path
4. If we've visited all N nodes AND can return to start → **cycle found!**
5. If stuck, **backtrack** and try a different node
6. If all options exhausted → **no solution**

### `is_safe()` Conditions
- There must be a direct **edge** from the previous node to the candidate
- The candidate must **not already be** in the current path

---

## 🗂️ Project Structure

```
campus_tour/
├── app.py                    ← Flask backend + Hamiltonian Cycle solver
├── campus_algorithm_demo.py  ← Standalone CLI demo (no Flask needed)
├── requirements.txt          ← Python dependencies
├── README.md                 ← This file
└── templates/
    └── index.html            ← Frontend UI (Canvas + animations)
```

---

## 🚀 Setup & Run

### Option 1 — Full Web App (Flask)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py

# Open in browser
http://localhost:5000
```

### Option 2 — CLI Demo (No dependencies)
```bash
python campus_algorithm_demo.py
```

---

## 🏛️ Campus Locations (10 Nodes)

| # | Location       | Description               |
|---|---------------|---------------------------|
| 0 | Main Gate      | Start/End of tour         |
| 1 | Admin Block    | Administration & offices  |
| 2 | Library        | Central knowledge hub     |
| 3 | CS Department  | Computer Science labs     |
| 4 | Cafeteria      | Food court & dining       |
| 5 | Sports Complex | Gymnasium & grounds       |
| 6 | Hostel Block   | Student residences        |
| 7 | Auditorium     | Events & seminars         |
| 8 | Medical Centre | Health & wellness         |
| 9 | Parking Lot    | Vehicle parking           |

---

## 🌐 API Endpoints

| Method | Route            | Description                   |
|--------|-----------------|-------------------------------|
| GET    | `/`             | Main web interface            |
| POST   | `/solve`        | Run Hamiltonian Cycle solver  |
| GET    | `/reset`        | Get default campus data       |

### POST `/solve` — Request Body
```json
{
  "graph": [[0,1,...], ...],     // N×N adjacency matrix
  "locations": [{"name": "..."}] // location metadata
}
```

### POST `/solve` — Response
```json
{
  "found": true,
  "path": [0, 2, 5, 7, 9, 6, 3, 1, 4, 8],
  "cycle": [0, 2, 5, 7, 9, 6, 3, 1, 4, 8, 0],
  "cycle_names": ["Main Gate", "Library", ...],
  "steps": [...],
  "backtrack_calls": 42,
  "time_ms": 0.1823,
  "edges": [[0,2],[2,5],...]
}
```

---

## 🎓 Academic Context

The **Hamiltonian Cycle Problem** is a classic problem in Graph Theory and Combinatorics:
- Belongs to the **NP-Complete** class
- Related to the famous **Travelling Salesman Problem (TSP)**
- No known polynomial-time algorithm exists
- This backtracking solution has **O(N!)** worst-case complexity
- Practical for small graphs (N ≤ 20), approximate methods needed for larger graphs

---

*Submitted as part of DAA (Design & Analysis of Algorithms)*

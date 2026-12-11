"""Implementasi algoritma pencarian jalur pada grid."""
from __future__ import annotations
import heapq
import math
import time
from collections import deque

SQRT2 = math.sqrt(2)
DIRS4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]

def heuristic(a, b, kind):
    dr, dc = abs(a[0] - b[0]), abs(a[1] - b[1])
    if kind == "manhattan":
        return dr + dc
    if kind == "euclidean":
        return math.hypot(dr, dc)
    if kind == "octile":
        return max(dr, dc) + (SQRT2 - 1) * min(dr, dc)
    raise ValueError("Heuristik tidak dikenal.")

def validate(grid, start, goal):
    if not isinstance(grid, list) or not grid or not all(isinstance(row, list) for row in grid):
        raise ValueError("Grid harus berupa matriks.")
    n, m = len(grid), len(grid[0])
    if any(len(row) != m for row in grid):
        raise ValueError("Ukuran setiap baris grid harus sama.")
    for row in grid:
        if any(cell not in (0, 1, 2) for cell in row):
            raise ValueError("Nilai sel hanya boleh 0 (rumput), 1 (tembok), atau 2 (lumpur).")
    for name, point in (("Start", start), ("Goal", goal)):
        if not isinstance(point, (list, tuple)) or len(point) != 2:
            raise ValueError(f"{name} harus berupa [baris, kolom].")
        r, c = point
        if not isinstance(r, int) or not isinstance(c, int) or not (0 <= r < n and 0 <= c < m):
            raise ValueError(f"Posisi {name} berada di luar grid.")
        if grid[r][c] == 1:
            raise ValueError(f"{name} tidak boleh berada di tembok.")
    if tuple(start) == tuple(goal):
        raise ValueError("Start dan Goal tidak boleh sama.")
    return n, m

def neighbors(grid, node, diagonal):
    rows, cols = len(grid), len(grid[0])
    dirs = DIRS8 if diagonal else DIRS4
    r, c = node
    for dr, dc in dirs:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == 1:
            continue
        is_diag = dr != 0 and dc != 0
        if is_diag and (grid[r + dr][c] == 1 or grid[r][c + dc] == 1):
            continue
        terrain = 5 if grid[nr][nc] == 2 else 1
        yield (nr, nc), terrain * (SQRT2 if is_diag else 1)

def reconstruct(parent, goal):
    path, cur = [], goal
    while cur is not None:
        path.append(list(cur))
        cur = parent.get(cur)
    return list(reversed(path))

def run_search(algorithm, grid, start, goal, diagonal=False, heuristic_kind="manhattan"):
    rows, cols = validate(grid, start, goal)
    start, goal = tuple(start), tuple(goal)
    if algorithm not in {"bfs", "dijkstra", "greedy", "astar"}:
        raise ValueError("Algoritma tidak dikenal.")
    if heuristic_kind not in {"manhattan", "euclidean", "octile"}:
        raise ValueError("Heuristik tidak dikenal.")
    t0 = time.perf_counter()
    parent = {start: None}
    explored_order = []
    found = False

    if algorithm == "bfs":
        queue = deque([start])
        while queue:
            cur = queue.popleft()
            explored_order.append(list(cur))
            if cur == goal:
                found = True
                break
            for nxt, _cost in neighbors(grid, cur, diagonal):
                if nxt not in parent:
                    parent[nxt] = cur
                    queue.append(nxt)
    else:
        g_score = {start: 0.0}
        closed = set()
        heap = []
        def priority(node, g):
            h = heuristic(node, goal, heuristic_kind)
            if algorithm == "dijkstra": return g
            if algorithm == "greedy": return h
            return g + h
        heapq.heappush(heap, (priority(start, 0), 0, start))
        while heap:
            _f, current_g, cur = heapq.heappop(heap)
            if cur in closed:
                continue
            closed.add(cur)
            explored_order.append(list(cur))
            if cur == goal:
                found = True
                break
            for nxt, step_cost in neighbors(grid, cur, diagonal):
                if nxt in closed:
                    continue
                new_g = current_g + step_cost
                if algorithm == "greedy":
                    if nxt in parent:
                        continue
                elif new_g >= g_score.get(nxt, float("inf")):
                    continue
                g_score[nxt] = new_g
                parent[nxt] = cur
                heapq.heappush(heap, (priority(nxt, new_g), new_g, nxt))

    path = reconstruct(parent, goal) if found else []
    cost = 0.0
    for a, b in zip(path, path[1:]):
        diagonal_step = a[0] != b[0] and a[1] != b[1]
        terrain = 5 if grid[b[0]][b[1]] == 2 else 1
        cost += terrain * (SQRT2 if diagonal_step else 1)
    elapsed = (time.perf_counter() - t0) * 1000
    return {
        "algorithm": algorithm, "found": found,
        "status": "Rute ditemukan" if found else "Tidak ada rute",
        "explored": len(explored_order), "order": explored_order,
        "path": path, "steps": len(path) - 1 if found else None,
        "cost": round(cost, 4) if found else None,
        "time_ms": round(elapsed, 4),
    }

def run_all(grid, start, goal, diagonal=False, heuristic="manhattan"):
    return {name: run_search(name, grid, start, goal, diagonal, heuristic)
            for name in ("bfs", "dijkstra", "greedy", "astar")}

def empty_grid(n):
    return [[0 for _ in range(n)] for _ in range(n)]

def scenario_definitions():
    g = empty_grid(10)
    yield ("S1 - Grid kosong", g, [0, 0], [9, 9], False, "manhattan",
           lambda r: all(x["found"] for x in r.values()) and r["bfs"]["steps"] == 18
           and abs(r["dijkstra"]["cost"] - 18) < 1e-6
           and abs(r["astar"]["cost"] - 18) < 1e-6)
    g = empty_grid(10)
    for r in range(10): g[r][5] = 1
    yield ("S2 - Tembok penuh", g, [0, 0], [9, 9], False, "manhattan",
           lambda r: all(not x["found"] for x in r.values()))
    g = empty_grid(10)
    for r in range(9): g[r][4] = 1
    for r in range(1, 10): g[r][7] = 1
    yield ("S3 - Labirin dengan celah", g, [0, 0], [9, 9], False, "manhattan",
           lambda r: all(x["found"] for x in r.values()) and
           abs(r["bfs"]["cost"] - r["dijkstra"]["cost"]) < 1e-6 and
           abs(r["astar"]["cost"] - r["dijkstra"]["cost"]) < 1e-6)
    g = empty_grid(10)
    for r in range(3, 7):
        for c in range(2, 8): g[r][c] = 2
    yield ("S4 - Terrain lumpur", g, [4, 0], [4, 9], False, "manhattan",
           lambda r: all(x["found"] for x in r.values()) and
           r["dijkstra"]["cost"] < r["bfs"]["cost"] and
           abs(r["astar"]["cost"] - r["dijkstra"]["cost"]) < 1e-6)
    g = empty_grid(10)
    yield ("S5 - Gerak 8 arah", g, [0, 0], [9, 9], True, "octile",
           lambda r: r["bfs"]["steps"] == 9 and
           abs(r["dijkstra"]["cost"] - 9 * SQRT2) < 1e-6 and
           abs(r["astar"]["cost"] - 9 * SQRT2) < 1e-6)
    g = empty_grid(10)
    for r, c in ((4,5),(6,5),(5,4),(5,6)): g[r][c] = 1
    yield ("S6 - Start terkurung", g, [5, 5], [9, 9], False, "manhattan",
           lambda r: all(not x["found"] and x["explored"] == 1 for x in r.values()))

def run_scenarios():
    results = []
    for name, grid, start, goal, diagonal, heur, check in scenario_definitions():
        actual = run_all(grid, start, goal, diagonal, heur)
        results.append({
            "name": name, "passed": bool(check(actual)),
            "results": actual,
            "summary": "; ".join(
                f"{k.upper()}: " + (f'{v["steps"]} langkah, biaya {v["cost"]}, {v["explored"]} node'
                                    if v["found"] else f'tidak ada rute ({v["explored"]} node)')
                for k, v in actual.items()
            )
        })
    return {"passed": sum(x["passed"] for x in results), "total": len(results), "scenarios": results}

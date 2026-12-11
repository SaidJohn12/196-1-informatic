
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import heapq
import random
import time
from collections import deque

WEIGHTS = (0.5, 1.0, 2.0, 3.0)


def link(grid, a, b):
    """Открыть проход между двумя смежными клетками (двустороннее ребро)."""
    grid[a].append(b)
    grid[b].append(a)


def neighbors(w, h, cell):
    """Соседи клетки по четырём направлениям внутри границ."""
    x, y = cell
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < w and 0 <= ny < h:
            yield (nx, ny)


def empty_grid(w, h):
    return {(x, y): [] for x in range(w) for y in range(h)}


def gen_binary_tree(w, h, rng):
    """Binary Tree: монета -> север (с откатом на восток у верхней стены)."""
    grid = empty_grid(w, h)
    for y in range(h):
        for x in range(w):
            if rng.random() < 0.5:
                cand = (x, y - 1) if y > 0 else ((x + 1, y) if x < w - 1 else None)
            else:
                cand = (x + 1, y) if x < w - 1 else ((x, y - 1) if y > 0 else None)
            if cand is not None:
                link(grid, (x, y), cand)
    return grid


def gen_sidewinder(w, h, rng):
    """Sidewinder: верхний ряд открыт вправо, ниже - 'комнаты' с проходом вверх."""
    grid = empty_grid(w, h)
    for x in range(w - 1):
        link(grid, (x, 0), (x + 1, 0))
    for y in range(1, h):
        run = [0]
        for x in range(1, w):
            if rng.random() < 0.5:
                link(grid, (x - 1, y), (x, y))
                run.append(x)
            else:
                cx = rng.choice(run)
                link(grid, (cx, y), (cx, y - 1))
                run = [x]
        cx = rng.choice(run)
        link(grid, (cx, y), (cx, y - 1))
    return grid


def gen_spanning_tree(w, h, rng):
    """Случайное остовное дерево: DFS со случайным выбором соседа."""
    grid = empty_grid(w, h)
    start = (0, 0)
    visited = {start}
    stack = [start]
    while stack:
        cell = stack[-1]
        unvisited = [n for n in neighbors(w, h, cell) if n not in visited]
        if unvisited:
            nxt = rng.choice(unvisited)
            link(grid, cell, nxt)
            visited.add(nxt)
            stack.append(nxt)
        else:
            stack.pop()
    return grid


def gen_random_growth(w, h, rng):
    """Random Growth: лабиринт 'растёт' из случайной клетки, веса клеток разные."""
    grid = empty_grid(w, h)
    start = (rng.randrange(w), rng.randrange(h))
    visited = {start}
    frontier = list(neighbors(w, h, start))
    while frontier:
        cell = frontier.pop(rng.randrange(len(frontier)))
        if cell in visited:
            continue
        attached = [n for n in neighbors(w, h, cell) if n in visited]
        link(grid, cell, rng.choice(attached))
        visited.add(cell)
        frontier.extend(n for n in neighbors(w, h, cell) if n not in visited)
    return grid


GENERATORS = {
    "binary-tree": gen_binary_tree,
    "sidewinder": gen_sidewinder,
    "spanning-tree": gen_spanning_tree,
    "random-growth": gen_random_growth,
}


def braid_maze(grid, w, h, p, rng):
    """С вероятностью p у каждого тупика открыть дополнительный проход."""
    if p <= 0:
        return
    for cell, ns in list(grid.items()):
        if len(ns) == 1 and rng.random() < p:
            cand = [n for n in neighbors(w, h, cell) if n not in ns]
            if cand:
                link(grid, cell, rng.choice(cand))


def make_costs(grid, w, h, rng, generator, traps, trap_cost, start, goal):
    """Стоимость входа в клетку. Ловушка дороже в trap_cost раз."""
    costs = {}
    for cell in grid:
        base = rng.choice(WEIGHTS) if generator == "random-growth" else 1.0
        if cell != start and cell != goal and rng.random() < traps:
            costs[cell] = base * trap_cost
        else:
            costs[cell] = base
    return costs

def rebuild_path(parent, goal):
    path, cur = [], goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]


def path_cost(path, costs):
    return sum(costs[cell] for cell in path[1:])


def bfs(grid, costs, start, goal):
    """Поиск в ширину: очередь FIFO, минимум шагов."""
    parent = {start: None}
    q = deque([start])
    visited = 0
    while q:
        cell = q.popleft()
        visited += 1
        if cell == goal:
            break
        for n in grid[cell]:
            if n not in parent:
                parent[n] = cell
                q.append(n)
    return rebuild_path(parent, goal), visited


def dfs(grid, costs, start, goal):
    """Поиск в глубину: стек LIFO, любой путь."""
    parent = {start: None}
    stack = [start]
    visited = 0
    while stack:
        cell = stack.pop()
        visited += 1
        if cell == goal:
            break
        for n in grid[cell]:
            if n not in parent:
                parent[n] = cell
                stack.append(n)
    return rebuild_path(parent, goal), visited


def dijkstra(grid, costs, start, goal):
    """Дейкстра: приоритетная очередь, минимум суммарной стоимости."""
    dist = {start: 0.0}
    parent = {start: None}
    pq = [(0.0, start)]
    visited = 0
    while pq:
        d, cell = heapq.heappop(pq)
        if d > dist.get(cell, float("inf")):
            continue
        visited += 1
        if cell == goal:
            break
        for n in grid[cell]:
            nd = d + costs[n]
            if nd < dist.get(n, float("inf")):
                dist[n] = nd
                parent[n] = cell
                heapq.heappush(pq, (nd, n))
    return rebuild_path(parent, goal), visited


SOLVERS = {"bfs": bfs, "dfs": dfs, "dijkstra": dijkstra}

def render(grid, w, h, trap_cells, path=None):
    """ASCII-картинка: ловушки '!', клетки пути 'o', иначе пробел."""
    def glyph(cell):
        if path and cell in path:
            return "o"
        if cell in trap_cells:
            return "!"
        return " "

    lines = ["+" + "---+" * w]
    for y in range(h):
        mid = ""
        for x in range(w):
            cell = (x, y)
            west_open = x > 0 and (x - 1, y) in grid[cell]
            mid += (" " if west_open else "|") + glyph(cell)
        lines.append(mid + "|")
        bottom = "+"
        for x in range(w):
            cell = (x, y)
            south_open = y < h - 1 and (x, y + 1) in grid[cell]
            bottom += ("   " if south_open else "---") + "+"
        lines.append(bottom)
    return "\n".join(lines)


def find_traps(costs):
    return {c for c, v in costs.items() if v != 1.0}

def main():
    ap = argparse.ArgumentParser(description="Поиск пути в лабиринте")
    ap.add_argument("--width", type=int, default=10)
    ap.add_argument("--height", type=int, default=8)
    ap.add_argument("--generator", default="random-growth",
                    choices=list(GENERATORS))
    ap.add_argument("--braid", type=float, default=0.0)
    ap.add_argument("--traps", type=float, default=0.0)
    ap.add_argument("--trap-cost", type=float, default=5.0)
    ap.add_argument("--solver", default="all",
                    choices=["bfs", "dfs", "dijkstra", "all"])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--start", default="0,0")
    ap.add_argument("--goal", default="")
    ap.add_argument("--show-paths", action="store_true")
    args = ap.parse_args()

    start = tuple(int(v) for v in args.start.split(","))
    goal = ((args.width - 1, args.height - 1) if not args.goal
            else tuple(int(v) for v in args.goal.split(",")))

    rng = random.Random(args.seed)
    grid = GENERATORS[args.generator](args.width, args.height, rng)
    braid_maze(grid, args.width, args.height, args.braid, rng)
    costs = make_costs(grid, args.width, args.height, rng, args.generator,
                       args.traps, args.trap_cost, start, goal)
    trap_cells = find_traps(costs)

    names = list(SOLVERS) if args.solver == "all" else [args.solver]
    results = []
    for name in names:
        t0 = time.perf_counter()
        path, visited = SOLVERS[name](grid, costs, start, goal)
        dt = (time.perf_counter() - t0) * 1000.0
        results.append((name, path, visited, dt))

    print(f"generator={args.generator} seed={args.seed} "
          f"braid={args.braid} traps={args.traps} trap-cost={args.trap_cost} "
          f"start={start} goal={goal}")
    print()
    header = f"{'algorithm':<10}{'found':>7}{'steps':>7}{'cost':>8}{'visited':>9}{'time':>10}"
    print(header)
    for name, path, visited, dt in results:
        ok = "Y" if path[-1] == goal else "N"
        steps = len(path) - 1 if path else -1
        print(f"{name.upper():<10}{ok:>7}{steps:>7}{path_cost(path, costs):>8.2f}"
              f"{visited:>9}{dt:>9.2f}ms")
    if args.show_paths:
        for name, path, visited, dt in results:
            print()
            print(f"--- {name.upper()} ---")
            print(render(grid, args.width, args.height, trap_cells,
                         set(path) if path else None))


if __name__ == "__main__":
    main()

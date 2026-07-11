import heapq
from gridworld import reconstruct, manhattan, fuel_of_path

# L3: Greedy best-first
def greedy(grid):
    start, goal = grid.start, grid.goal
    pq = [(manhattan(start, goal), start)]
    parent = {start: None}
    visited = {start}
    order = []
    expanded = 0
    while pq:
        h, cur = heapq.heappop(pq)
        expanded += 1
        order.append(cur)
        if cur == goal:
            path = reconstruct(parent, cur)
            return {
                "path": path,
                "cost": fuel_of_path(grid, path),
                "steps": len(path) - 1,
                "expanded": expanded,
                "order": order,
                "cost_label": "COST"
            }
        for nb in grid.neighbors(cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                heapq.heappush(
                    pq,
                    (manhattan(nb, goal), nb)
                )
    return {
        "path": None,
        "cost": None,
        "steps": None,
        "expanded": expanded,
        "order": order,
        "cost_label": "COST"
    }

# L3: A*
def astar(grid):
    start, goal = grid.start, grid.goal
    pq = [(manhattan(start, goal), 0, start)]
    dist = {start: 0}
    parent = {start: None}
    closed = set()
    expanded = 0
    order = []

    while pq:
        f, g, cur = heapq.heappop(pq)
        if cur in closed:
            continue
        closed.add(cur)
        expanded += 1
        order.append(cur)
        if cur == goal:
            path = reconstruct(parent, cur)
            return {
                "path": path,
                "cost": g,
                "steps": len(path) - 1,
                "expanded": expanded,
                "order": order,
                "cost_label": "COST"
            }
        for nb in grid.neighbors(cur):
            if nb in closed:
                continue
            r, c = nb
            new_g = g + grid.enter_cost(r, c)
            if nb not in dist or new_g < dist[nb]:
                dist[nb] = new_g
                parent[nb] = cur
                new_f = new_g + manhattan(nb, goal)
                heapq.heappush(
                    pq,
                    (new_f, new_g, nb)
                )
    return {
        "path": None,
        "cost": None,
        "steps": None,
        "expanded": expanded,
        "order": order,
        "cost_label": "COST"
    }